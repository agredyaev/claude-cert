# December 2026 exam-realism review (2026-12-16)

## Reviewed source and scope

The [December 7 Professional exam guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf) specifies 70 items (60 scored, 10 unscored), 120 minutes, and domain weights 18/13/21/17/16/7/8. The earlier 63-item, 38-task blueprint and its pinned readiness forms are retained as historical controls, **not an authoritative current-exam simulation**. The official guide is authoritative. The December diagnostic tests 39/39 skills, one original four-option single-response question each, with 156 individual rationales. It is not a weighted, independently calibrated 70-item exam or an official scaled score. No live exam items or third-party questions were copied.

## Foundation scenario bank

30 of the 90 original items changed substantively across all six case families. The updated questions use concrete artifacts, error messages, conflicting data, constraints, and alternative implementations with distinct consequences. The scenario engine still draws four of six cases, 60 questions in 120 minutes. Version 3 starts a new browser attempt rather than mixing answered questions with replaced content.

Same diagnostic implementation and 87 single-response items per version; ties count fractionally, random four-option chance is 25%. Results are estimates on the available practice corpus, not exam outcomes.

| Shortcut | v2 | v3 |
|---|---:|---:|
| Classifier trained on Foundation core, options only | 42.5% | 35.6% |
| Same classifier, including stem/scenario features | 19.5% | 31.0% |
| Leave-one-case-out, options only | 37.4% | 42.5% |
| Leave-one-case-out, surface features | 31.0% | 40.2% |
| Shortest option | 32.2% | 33.2% |
| Fewer than 10 normalized explanation tokens | 65/90 | 37/90 |

The new items improve concrete decision-making and reduce one transfer shortcut, but regression on leave-case attacks means cue resistance remains unresolved. Do not select or rewrite pinned held-out keys based on classifier results, and do not loosen validation thresholds.

## December Professional diagnostic

A first wording pass exhibited strong length/style cues. After rewriting all 156 alternatives with more parallel decision axes, the legacy Professional-trained options-only attack fell from 89.7% to 41.7%; longest-option from 57.3% to 35.0%; shortest-option rose from 1.7% to 21.4%, much closer to the 25% chance baseline. The final reproducible audit with proper keyed metadata yields 62.2% on surface features including stem/scenario and 41.7% options-only. This is not passing evidence of cue resistance. The diagnostic is for learning with feedback, not readiness scoring.

## Release boundary

The historical 70-lens gate has three failures (06 stem-overlap, 12 surface attack, 21 same-objective strategy prior). It is not a gate for the current blueprint. Production publication remains blocked until current Professional theory, practice, weighted forms and separate held-out assessment are based on the December guide, the content is reviewed against public primary documentation, and independent cue-resistance checks pass. The 39-item practice is an initial diagnostic and not a substitute for this migration.

Commands:
- `uv run --no-project python validation/architect/audit_scenario_content.py`
- `uv run --no-project python validation/architect/audit_professional_dec2026.py`
- `uv run --no-project node utils/test_professional_dec2026.mjs`
