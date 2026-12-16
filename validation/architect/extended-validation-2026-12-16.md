# Extended validation — 2026-12-16

Base candidate: `34bf54b`. This is a local audit and hardening iteration, not an official exam validation or a published release.

## Core bank: repeatability and independent ablation

All 70 existing lenses were rerun without threshold changes. 67 pass; 06, 12 and 21 remain Professional blockers. The ordinary Foundation and Professional JSON banks and readiness membership were not modified in this iteration. Detecting these issues does not imply the remaining correct answers were individually reverified against changing product documentation.

New diagnostic `audit_training_generalization.py` learns surface cues on ordinary training only. It also excludes each complete objective in turn from training, evaluates that objective's single-answer training items, and separately ablates all stem and objective text when testing the held-out forms. Ties are scored as fractional expected hits.

| Measure | Foundation | Professional |
|---|---:|---:|
| Ordinary practice, leave-one-objective-out | 49.3% (288) | 46.3% (228) |
| Held-out, full existing surface features | 33.3% (171) | 41.1% (95) |
| Held-out, option text only | 38.0% | 37.4% |
| Single-answer random baseline | 25.0% | 25.0% |

These are shortcut diagnostics, not learner scores. They show that a passed held-out surface gate is not proof that ordinary practice is free from systematic stylistic cues. The held-out sets have been reviewed in the earlier release iteration and are best regarded as internal regression forms rather than externally blind psychometric evidence. A genuine independent human/learner assessment is still required.

## Separate scenario simulator (90 original items)

This corpus previously did not enter the 70 main validation lenses. The new `audit_scenario_content.py` evaluates all 87 single-answer items, item-grouped generalization (leave one whole case family out), random baseline, key position, approximate domain weights, all 15 case combinations, and short explanations. The audit is a transparent diagnostic; current release gates are unchanged.

Answer-hidden review: three unedited questions per scenario family (18 total, including all three MR items), shuffled options, deterministic sample. The reviewer's selected keys agreed 18/18 with stored keys. This was an internal model review, not independent endorsement or statistical proof. Obvious alternatives and brief feedback were identified even with key agreement.

Editorial changes:
- 18 scenario questions now use more comparable alternatives with explicit causal explanations.
- Two prompt-comparison exercises now include concrete competing prompt text; a further two questions were clarified for scenario linkage and distinction from mandatory authorization.
- Consistent wording/punctuation across all alternatives, followed by deterministic source option permutation. Source single-answer key positions A/B/C/D: 25/18/22/22; the browser independently randomizes the display order for each attempt.
- Scenario corpus version incremented to 2 because previously saved option-index choices would not be safe to reuse against revised option text/order. Old scenario attempts remain in their version-specific local storage but are not loaded in version 2. Ordinary bank progress is unaffected.

| Diagnostic | v1 baseline | v2 candidate |
|---|---:|---:|
| Shortest-option heuristic | 42.3% | 32.2% |
| Core-trained surface attack | 21.8% | 19.5% |
| Core-trained options-only attack | 37.9% | 42.5% |
| Leave-one-case-out surface attack | 40.2% | 31.0% |
| Leave-one-case-out options-only attack | 54.0% | 37.4% |
| Explanations shorter than 10 normalized tokens | 84/90 | 65/90 |

A mixed result: grouped generalization and length-only guessing improve appreciably, but the externally trained options-only heuristic regresses. The diagnostic flags remain visible and no stricter readiness claim is made. Weak feedback in 65 items still needs editorial expansion; the two highest-priority case families for further cue review are coding and CI. The scenario question-text overlap check found no core-bank similarities at the chosen 0.58 Jaccard diagnostic threshold; it does not prove semantic independence.

Each four-case draw has 60 questions (16/12/12/12/8 by domain, already disclosed in the UI); exact weighted practice and ordinary readiness use 16/11/12/12/9. Every scenario combination has 1–3 MR items. The scenario mock approximates the published weights rather than simulating the actual test perfectly.

## Runtime robustness

- Strictly validate persisted version, cases, question IDs, option permutations, current index, answer cardinality, deadline invariants and marks before restoring.
- Reject corrupt or obsolete persisted state gracefully and start from the intro.
- Check time at every answer, mark and navigation event; the user cannot record a late answer merely because an interval callback is delayed.
- Test exact deadline boundary, malformed persisted records and simulated production input event after deadline using the dependency-free DOM harness.
- Regenerate and verify generated scenario HTML JSON matches the source bank, and deployed JS equals the source.

Final regression: Rivet captures 5187–5198, 67/70 original lenses, anti-slop PASS, exam engine PASS, rendered exam PASS, scenario test including UI-handler simulation PASS, readiness manifest 4/4 PASS. The build/data parity checks also passed. No live browser or independent learner validation was performed in this iteration.

No GitHub Pages release while primary quality gates are red. The new diagnostic scripts are also run by the deployment workflow, without changing any required threshold.
