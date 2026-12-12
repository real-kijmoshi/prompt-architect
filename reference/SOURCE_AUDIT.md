# Research audit — 2026-12-12

V4 is a new synthesis of the uploaded v3 package, the original 20 linked sources and targeted supplementary research. The original source pages were reopened; relevant passages and selected methodological claims were inspected. This is not a five-times full-text reread or an independent replication of the vendors' experiments. The table maps source evidence to design decisions; those decisions are our synthesis, not statements of measured v4 performance. The inherited handbook is retained as historical background, with v4 caveats taking priority.

## Original sources

| ID | Source | Design consequence / limits |
|---|---|---|
| S01 | [OpenAI, Prompting GPT-6.2 in Codex](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) | State the review criteria and expected outcome; calibrate reasoning effort and parallel work to task depth. Advice concerns Codex and its model family, not a universal API recipe. |
| S02 | [Anthropic, Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Explicit constraints, useful examples, structured inputs, model-specific tuning. The reported long-context gain is conditional on their tests, not a general 30% guarantee. |
| S03 | [OpenAI, Codex Prompting Guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide) | Autonomous coding and tool use require a clear execution posture and actual supported tools. This guide targets an earlier Codex generation; do not blindly copy its scaffolding. |
| S04 | [OpenAI, Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) | Reduce mandatory file reads, simplify instructions and skill descriptions when models become more capable. V4 shrinks the always-loaded core and routes references. |
| S05 | [Anthropic, Claude Code best practices (2025)](https://www.anthropic.com/research/claude-code-best-practices) | Tooling, feedback and project-specific context matter. The page now directs readers to maintained docs (S21); treat historic workflows as conditional. |
| S06 | [Cursor, Agent best practices](https://cursor.com/blog/agent-best-practices) | Model, tool set and instructions form a harness; use native capabilities and appropriate planning instead of duplicating them in prompts. |
| S07 | [Anthropic, Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Context is scarce; retrieve selectively, maintain durable state where necessary, tune instruction altitude. |
| S08 | [Birgitta Böckeler, Context engineering for coding agents](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html) | Separate configuration mechanisms and decide when context is activated; do not confuse repo rules, skills and task-specific content. |
| S09 | [OpenAI API, Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) | Use proper message authority, precise output contracts and repeatable evaluation. API model examples are snapshots, not permanently valid IDs. |
| S10 | [GitHub Docs, Prompt engineering for Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering) | Give relevant context, clear requirements and examples where useful; iterate with review. Applies to Copilot surfaces, not identical tooling everywhere. |
| S11 | [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/) | Agent-readable repos and mechanically enforced invariants improve execution. A lean map and conditional deeper docs beat an enormous always-loaded manual. Case study, not proof every project needs the same harness. |
| S12 | [Anthropic, Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | Persist feature status and handoffs for cross-session work. One-feature-at-a-time is an approach used in that environment, not a universal rule. |
| S13 | [Anthropic, Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps) | Independent evaluation and contract-based verification can help on ambitious tasks; the later model supported removing sprint scaffolding. Separate cost from quality. |
| S14 | [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Prefer simple composable workflows; use agents for tasks where flexible action is necessary. Its tooling landscape is explicitly dated. |
| S15 | [Cursor, Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents) | Parallel work needs coordination and integration. Reported issues with flat coordination motivate role separation when justified, not a compulsory hierarchy for every team. |
| S16 | [GitHub Blog, How to write a great agents.md](https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/) | Real commands, scoped conventions and explicit boundaries belong in repo guidance. Example-driven repository analysis does not prove a fixed optimal line count. |
| S17 | [Anthropic, Building a C compiler with parallel Claudes](https://www.anthropic.com/research/building-c-compiler) | Parallel agents benefit from verifiable tasks, usable logs and robust tests. The experiment was expensive and domain-specific; not a recommendation to default to 16 agents. |
| S18 | [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Separate actual outcomes from traces, combine graders, measure repeated success. Start with representative failures and include cases where behavior should not occur. |
| S19 | [Anthropic, Equipping agents with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) | Progressive disclosure and reusable skill bundles. Treat third-party skill content and scripts as potentially untrusted. |
| S20 | [OpenAI, Run long horizon tasks with Codex](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex) | A clear spec, validation loop and persistent plans/state support lengthy execution; this is a stress-test case, not a universal guarantee of duration or autonomy. |

## Additional sources consulted for v4

| ID | Source | Design consequence / limits |
|---|---|---|
| S21 | [Claude Code, current best practices](https://code.claude.com/docs/en/best-practices) | Tell the agent what it cannot discover itself, give it checks, keep project rules lean and enforce inflexible requirements mechanically. |
| S22 | [OpenAI, Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) | Combine deterministic metrics with calibrated judges; address verbosity and presentation-order bias. V4 uses separate single-answer judgments and randomized run order, not an implemented pairwise judge. |
| S23 | [Agrawal et al., GEPA, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html) | Reflect on failure evidence, test proposed instruction revisions. The paper's measured improvements are task-specific. V4 implements a simpler bounded revision loop, not the paper's Pareto evolutionary algorithm. |
| S24 | [DSPy optimization overview](https://github.com/stanfordnlp/dspy/blob/main/docs/docs/learn/optimization/overview.md) | Distinguish development, validation and untouched test data. Search results were consulted for this additional reference; v4's actual split and gate are locally defined, not copied from DSPy. |

## Conflicts resolved in v4

| Tension | V4 rule |
|---|---|
| Detailed guidance vs. lean instructions | Detail is justified by uncertainty, risk or observed failure, not model age alone. |
| Documents first vs. cacheable stable prefix | Proper message authority first; ordering within variable data can be tuned separately. |
| Test everything vs. avoid forced checks | Require observable evidence proportionate to the task, with actual checks enforced outside prose where necessary. |
| Independence of evaluator vs. cost | Use deterministic checks when possible; add a separate judge where needed; calibrate with human labels. |
| Autonomous execution vs. approvals | Respect actual permission and previously granted specific authorization; don't request duplicate approval merely because the action is external. |
| Single feature/session vs. more capable agents | Select work units by dependencies, reversibility, context and validation, not a fixed number. |
| Optimize brevity vs. preserve intent | Keep necessary constraints; compare performance before declaring a shorter prompt better. |

## Claims deliberately not generalized

The original handbook includes numerical suggestions (example count, line count, output token count, evaluation count), provider-specific advice, and historical harness experiments. They are illustrative starting points. In particular, JSON is not intrinsically safer from model edits; permissions, schemas and change validation are the actual controls. An independent judge is not necessarily more accurate without calibration; the number of cases here is a design choice, not a claim of statistical power. The core cannot guarantee security, behavior or execution permissions.
