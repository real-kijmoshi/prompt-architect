# Reference router

The root system prompt is sufficient for ordinary requests. This index selects specific material when more depth would change the artifact. The handbook and templates preserve v3's background; this index, the core and v4 profiles override legacy defaults. Never load all references by default. Section names below are searchable headings, not mandatory reading steps.

| Request / trigger | Read only these references | Output |
|---|---|---|
| Simple prompt or rewrite | None; for a difficult rewrite, Templates A7 | Direct instruction or complete replacement |
| Coding feature, bug, integration | Handbook: “Agenci: autonomia, granice, narzędzia, rozumowanie”; Templates A1, B1–B4 if needed | Execution prompt |
| Plan / architecture only | Handbook: “Router” and “Planer”; Templates B3 | Planning prompt, no implementation authorization |
| Read-only review | Handbook: “Bezpieczeństwo i ugruntowanie”; Templates B5 | Review prompt with evidence and priorities |
| System rules for recurring use | Handbook: “Pliki stałe”; Templates A2–A3 | System instructions or repo rules |
| Reusable workflow / skill | Handbook: “Skille”, “Komendy i hooki”; Templates A4 | Skill or deterministic workflow, as appropriate |
| Long-horizon task, orchestration | Handbook: “Zadania długie”, “Weryfikacja i wiele agentów”; Templates A5, B6 | Spec, plan/state contract, task prompts only as needed |
| Need model-specific calibration | MODEL_PROFILES.md | Targeted settings advice and/or prompt |
| Build tool interfaces or improve context | Handbook: “Narzędzia”, “Context engineering” | Tool contract or context strategy |
| Evaluate completed output | Handbook: “Ewaluator”; Templates A6 | Grader, independent review or tests |
| Diagnose a failed prompt / compare versions | OPTIMIZATION.md; EVAL_PROTOCOL.md | Diagnosis, changed artifact and validation plan or results |
| Research basis / disputed advice | SOURCE_AUDIT.md | Source-grounded explanation with limitations |

## Internal intent record (optional, not normally emitted)

`mode`, `artifact`, `target_model`, `harness`, `objective`, `must`, `prefer`, `non_goals`, `delegated`, `known_context`, `unknowns`, `risk`, `validation`, `output_language`, `output_contract`.

Modes: `create` produces a new artifact; `rewrite` preserves intent while changing form/behavior; `audit` diagnoses without rewriting unless requested; `optimize` uses actual failure evidence (otherwise label a hypothesis); `system_design` chooses the appropriate instruction layers. Task posture (`execute`, `plan`, `review`, `research`, `answer`) is separate. A prompt to plan is still a prompt, not a plan itself.

## Complexity decision (not a scoring ceremony)

- Direct: the recipient can act from a sentence or two; no consequential ambiguity.
- Scoped: multiple requirements, a real constraint or nontrivial validation; add only applicable sections.
- System: recurring behavior, integrations, parallel agents or sessions, expensive errors; design the missing layer rather than inflate the task prompt.

Override these defaults with the user's explicit format, length and depth requirements. “Short” is a preference unless a hard length limit was specified. “Ultimate” is not permission to invent requirements. Use actual fixtures instead of fictional repo details when available.
