# Model and harness profiles

Snapshot of guidance checked 2026-12-12. These are starting hypotheses, not promises about an individual model. A model and its harness are distinct: a raw API call may lack the retrieval, compaction, tools, approvals or developer instructions supplied by an IDE or CLI. Do not infer access from a product name.

| Target | Good starting design | Avoid | Confirm externally |
|---|---|---|---|
| GPT-6 family / Codex | Outcome + relevant project context + what review checks. Prefer existing patterns. For difficult investigations, select effort appropriate to depth if the harness supports it. | Legacy anti-laziness pushes, redundant forced reads, step-by-step reasoning rituals, mandatory parallel work. | Available model ID, reasoning effort options, subagent support, sandbox, UI/browser tools. |
| Claude / Claude Code | Clear request and rationale, concrete examples for ambiguous behavior, relevant file references. Use a concise CLAUDE.md and a real check for complex changes. | Blindly copying a prior generation's forceful prompting, broad tool triggers, assuming prefill or a specific thinking setting works. | Exact model version, current API options, skills discovery, permissions, hooks. |
| Cursor / Copilot | Give relevant repo context and actual target, use native planning/review tools where useful, let harness retrieve related files. | Repeating native system rules or assuming every product surface supports identical editing/tools. | Selected model, interface, indexed files, agent vs chat, tool access. |
| Smaller or unknown model | Portable instructions, bounded scope, explicit output and small examples if they help. Decompose based on observed performance. | Vendor-specific syntax, assumed tools or arbitrary “think harder” directives. | Supported context/output length, schemas, test behavior. |
| Raw API | Separate trusted instructions from data; use runtime schemas, permissions, context budgets, and versioned evaluations where supported. | Pretending prompt text changes runtime settings or guarantees schema/security. | Endpoint, model snapshot, parameters, truncation policy, context and pricing. |
| Multi-agent / long-horizon | Use independent work units, interface contracts and checkpoints; compare against simpler execution. | Treating worker count or session count as a quality target. | Isolation, state persistence, conflict handling, budget, integration ownership. |

## Reconcile context placement and caching

Stable instructions belong at their proper message authority. For long documents inside the user data payload, try placing documents before the query; do not move untrusted text into a trusted instruction role. For repeated API calls, a stable prefix and variable payload can help caching if the provider supports it. These are compatible choices at different layers. Measure for your deployment.

## Update procedure

When changing the model or harness, retain the previous prompt/configuration, rerun representative cases, then ablate unnecessary scaffolding. Add instructions for actual failures or clear requirements rather than applying every tip. Use vendor documentation to verify parameter names; no profile in this package configures the user's API automatically.

Sources: S01–S05, S07–S10, S13, S21 in SOURCE_AUDIT.md.
