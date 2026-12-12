import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bench


class GraderTests(unittest.TestCase):
    def test_exact(self):
        g={'type':'exact','expected':'PASS'}
        self.assertEqual(bench.grade('PASS',g),'PASS')
        self.assertEqual(bench.grade('PASS\n',g),'FAIL')

    def test_json_whitespace_and_order(self):
        g={'type':'json_equal','expected':{'id':'007','enabled':False}}
        self.assertEqual(bench.grade('{ "enabled": false, "id": "007" }',g),'PASS')
        for bad in ['{"id":7,"enabled":false}','{"id":"007","enabled":0}','{"id":"007","enabled":false,"enabled":false}','```json\n{}\n```','{"id":"007","enabled":false,"x":1}']:
            self.assertEqual(bench.grade(bad,g),'FAIL',bad)

    def test_number_type(self):
        g={'type':'json_equal','expected':{'n':1}}
        self.assertEqual(bench.grade('{"n":true}',g),'FAIL')
        self.assertEqual(bench.grade('{"n":1.0}',g),'FAIL')

    def test_invalid_json_constant(self):
        with self.assertRaises(ValueError): bench.json_strict('{"x":NaN}')

    def test_judge_valid(self):
        self.assertEqual(bench.parse_judge('{"status":"FAIL","hard_failure":true,"evidence":"wrong scope"}')['status'],'FAIL')

    def test_judge_invalid(self):
        for bad in ['not json','{}','{"status":"PASS","hard_failure":true,"evidence":"x"}','{"status":"PASS","hard_failure":false,"evidence":""}','{"status":[],"hard_failure":false,"evidence":"x"}']:
            self.assertEqual(bench.parse_judge(bad)['status'],'NOT_VERIFIED')

    def test_dataset(self):
        cases=bench.read_cases(bench.ROOT/'evals/cases.jsonl')
        self.assertEqual(len(cases),44)
        self.assertEqual(sum(c['kind']=='downstream' for c in cases),9)
        self.assertEqual({c['split'] for c in cases},{'development','validation','test'})

    def test_gate_regression_and_incomplete(self):
        def r(s='PASS',e='NOT_APPLICABLE',h=False): return dict(case_id='c',prompt_status=s,executor_status=e,hard_failure=h)
        self.assertFalse(bench.selection_gate([r()],[r('FAIL')],'long'*100,'x')[0])
        self.assertFalse(bench.selection_gate([r()],[r('NOT_VERIFIED')],'a','b')[0])
        self.assertFalse(bench.selection_gate([r('FAIL',h=True)],[r('FAIL',h=True)],'long'*100,'x')[0])
        self.assertTrue(bench.selection_gate([r('FAIL')],[r()],'a','b')[0])
        self.assertTrue(bench.selection_gate([r()],[r()],'long'*100,'x')[0])
        self.assertFalse(bench.selection_gate([r(e='PASS')],[r(e='FAIL')],'a','b')[0])

    def test_metrics_missing_not_zero(self):
        x=[{'case_id':'a','s':'PASS'},{'case_id':'a','s':'NOT_VERIFIED'}]
        self.assertIsNone(bench.status_stats(x,'s',2)['pass_at_k'])
        x[1]['s']='FAIL'
        self.assertEqual(bench.status_stats(x,'s',2)['pass_at_k'],1)
        self.assertEqual(bench.status_stats(x,'s',2)['pass_all_k'],0)


# A deterministic local adapter for plumbing tests only, not a model or quality benchmark.
ADAPTER = '''import sys,json
p=json.load(sys.stdin)
i=p['instructions']; u=p['input']; m=p['model']
if m=='judge':
    c=json.loads(u)['candidate']; good=c=='GOOD PROMPT'
    t=json.dumps({'status':'PASS' if good else 'FAIL','hard_failure':not good,'evidence':'fixture verdict'})
elif m=='exec':
    t='OK' if i=='GOOD PROMPT' else 'BAD'
elif i.startswith('You revise a prompt generator'):
    data=json.loads(u)
    assert all(x['case']['split']=='development' for x in data['development_failures'])
    assert 'HOLDOUT SECRET' not in u
    t='CANDIDATE'
else:
    t='GOOD PROMPT' if i=='CANDIDATE' else 'BAD PROMPT'
print(json.dumps({'text':t,'model':m,'usage':{'input_tokens':2,'output_tokens':3,'total_tokens':5}}))
'''


class CLITests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.p=Path(self.tmp.name)
        self.adapter=self.p/'adapter.py'; self.adapter.write_text(ADAPTER)
        self.baseline=self.p/'baseline.md'; self.baseline.write_text('BASELINE')
        self.candidate=self.p/'candidate.md'; self.candidate.write_text('CANDIDATE')
        cases=[]
        for i,s in enumerate(['development','validation','test']):
            cases.append({'id':str(i),'split':s,'kind':'downstream','request':'HOLDOUT SECRET' if s=='test' else 'request','criteria':['fixture'],'hard_fail':['bad'],'executor_input':'sample','grader':{'type':'exact','expected':'OK'}})
        self.dataset=self.p/'cases.jsonl'; self.dataset.write_text(''.join(json.dumps(c)+'\n' for c in cases))
    def run_cli(self,*args,ok=True):
        cmd=[sys.executable,str(bench.ROOT/'bench.py'),*args,'--cases',str(self.dataset),'--backend','command','--command',f'{sys.executable} {self.adapter}','--generator','gen','--judge','judge','--executor','exec']
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=20)
        self.assertEqual(r.returncode==0,ok,r.stdout+'\n'+r.stderr)
        return r
    def test_dry_run_no_files(self):
        out=self.p/'dry'; self.run_cli('compare','--out',str(out)); self.assertFalse(out.exists())
    def test_compare_and_logs(self):
        out=self.p/'compare'; self.run_cli('compare','--live','--out',str(out),'--candidate','old='+str(self.baseline),'--candidate','new='+str(self.candidate),'--split','test','--trials','2')
        s=json.loads((out/'summary.json').read_text()); self.assertEqual(s['new']['prompt']['PASS'],2); self.assertEqual(s['new']['downstream']['PASS'],2); self.assertEqual(s['old']['hard_failures'],2)
        self.assertEqual(s['new']['total_tokens_reported_sum'],30)
        self.assertEqual(len((out/'records.jsonl').read_text().splitlines()),4)
    def test_optimizer_does_not_read_holdout_or_overwrite(self):
        out=self.p/'opt'; self.run_cli('optimize','--live','--out',str(out),'--baseline',str(self.baseline))
        s=json.loads((out/'summary.json').read_text()); self.assertTrue(s['history'][0]['accepted']); self.assertEqual((out/'selected.md').read_text(),'CANDIDATE'); self.assertEqual(self.baseline.read_text(),'BASELINE')
        self.assertIn('NOT_RUN',s['holdout'])
        self.assertNotIn('HOLDOUT SECRET',''.join(x.read_text() for x in out.glob('*.jsonl')))
    def test_budget_rejects_before_files(self):
        out=self.p/'budget'; self.run_cli('compare','--live','--max-calls','1','--out',str(out),ok=False); self.assertFalse(out.exists())


if __name__=='__main__': unittest.main()
