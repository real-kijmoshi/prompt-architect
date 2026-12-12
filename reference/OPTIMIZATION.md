# Failure-driven prompt optimization

Do not confuse editing a prompt with demonstrating that it is better. Treat each instruction as an intervention with a cost and a testable expected effect.

## Choose the correct layer

| Observed symptom | Diagnose before editing | Candidate intervention |
|---|---|---|
| Wrong goal / incomplete output | Is the requirement explicit? Did the generator drop it? | Preserve goal and make the relevant acceptance criterion explicit. |
| Invented repository facts | Did the model have access? Did retrieval return the right material? | Fix retrieval or specify conditional discovery; do not add fictional details. |
| Wrong action or overreach | Check authorization and tool exposure. | Reduce tool permissions or add an explicit scope boundary. |
| Stops after a plan | Verify task posture and available tools/budget. | Clarify authorized execution and finish line; fix budget or runtime issues separately. |
| Repetitive calls / oversized prompts | Inspect tool traces and compare a lean baseline. | Remove redundant rules; narrow triggers; reduce context. |
| Bad format | Determine if a schema can enforce it. | Use runtime schema first, examples or tighter wording when useful. |
| Passes tests but fails actual workflow | Check grader, fixture and coverage. | Improve acceptance tests; prevent gaming. |
| Fails because dependencies/services absent | Verify environment. | Repair harness or report blocker; don't ask the model to hallucinate success. |
| Subjective quality mediocre | Calibrate review criteria and references. | Supply concrete direction; independent review if justified. |
| Repeated errors from ambiguous rules | Locate conflicting authorities. | Clarify priority, consolidate duplicative rules. |

## Loop

1. Freeze baseline, requirements, model, tools, fixture and grader. Record version and input/output evidence. Separate development, validation and held-out examples before proposing changes.
2. Reproduce failures if feasible. Classify them as prompt, context, model capability, tool, environment, grader or mixed. A root-cause claim needs evidence; otherwise label it a hypothesis.
3. Propose a small change (addition, deletion, clarification, moved responsibility, or no prompt change). Record which failure it should address and which existing behavior it might harm. Never give the optimizer held-out labels.
4. Test candidate and baseline on development/validation under equivalent settings. Keep all variants, including rejected ones. Compare success, hard failures, missing verification, token/call cost and latency; a shorter instruction is beneficial only if behavior survives. Use a separate evaluator and deterministic graders where applicable. Audit evaluator disagreements.
5. Promote only after a predeclared gate and fresh holdout check. A regression in a critical requirement blocks promotion. If evidence is weak or mixed, retain baseline or call the result inconclusive. The included engine selects a validation candidate for human review, never overwrites the baseline.
6. Add real production failures as regression cases, replace contaminated holdouts, and repeat only while gains justify cost. No unbounded improvement loops.

## Suggested failure log

```json
{
  "case_id": "case-123",
  "baseline": "hash or version",
  "expected": "observable requirement",
  "observed": "actual output or tool result",
  "evidence": ["redacted log reference"],
  "cause": "prompt|context|model|tool|environment|grader|mixed|unknown",
  "hypothesis": "candidate intervention and expected effect",
  "status": "NOT_RUN"
}
```

This is inspired by the reflection-and-evaluation approach described in GEPA (S23), not an implementation of GEPA's evolutionary search or a claim that its measured gains transfer here. The included runner uses a bounded single-candidate-at-a-time loop for transparency. See EVAL_PROTOCOL.md for actual implemented gates and limits.
