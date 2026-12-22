# CCAR Architect Training

> [Practice validation and limitations (2026-12-22)](validation/architect/practice-validation-2026-12-22.md)

> Professional blueprint (2026-12-07) — the December 7 official guide defines 70 items (60 scored, 10 unscored) and 39 skills. The new original diagnostic covers 39/39 skills. Draft timed Form A contains 70 further original items, with 60 scored approximating the new domain weights and 10 simulated unscored items. Its [strict form audit and blind-review protocol](validation/architect/dec2026-mock-a-review.md) are separate from historical validation gates; Form A remains a practice draft. An independent 70-item Form B is pending. The prior 63-item forms remain legacy controls, not evidence of current-exam readiness. See [December blueprint audit](validation/architect/dec2026-review.md).

Task-first preparation for Claude Certified Architect — Foundations (CCAR-F) and Architect — Professional (CCAR-P).

Live site: https://agredyaev.github.io/claude-cert/

## Scope

Only the Architect path is a product surface:

1. CCAR-F — Architect Foundations
2. CCAR-P — Architect Professional

Foundation → Professional is the training sequence used here. Anthropic does not require Foundation as a formal prerequisite for Professional.

Developer and Associate source directories are inherited from upstream history and are not part of the published product.

## Training model

diagnostic → targeted material → solve → explain → rationale → transfer → spaced review → timed mock → current-product checkpoint → held-out readiness

In Study mode, selecting an option does not immediately reveal the answer. The learner first writes a short explanation of the governing constraint and records confidence (low / medium / high). Only then is the answer graded and the rationale for every option shown. Confidence never changes the score; it only changes review priority and spacing.

Progress is based on task-statement mastery rather than pages read.

### Two-evening intensive route

1. Evening 1 (Foundation): take the quick diagnostic, use the Decision Map and targeted domain drills for missed objectives, and finish a small weak-spot review. Explain the governing constraint before revealing each answer.
2. Evening 2: complete one four-case scenario exam under timed conditions, review the mistakes by objective, then attempt an untouched readiness form only if the missed concepts have been remediated. Keep alternative forms for a later independent attempt.

For Professional preparation, repeat the diagnostic → targeted guidance → capstone → untouched readiness route for its separate objectives. A successful unofficial practice attempt is evidence of preparation, not a prediction or guarantee of an official exam score.

### Foundation

- 5 official domains
- 30 official task statements
- 6 official scenario families
- weighted question drills
- MC + MR format practice
- four hands-on labs
- three non-overlapping held-out 60-question readiness forms
- scenario exam simulator: four connected case families per attempt, assembled from six scenario families with 90 original items

### Professional

- 7 official domains
- 38 official objectives
- weighted architecture scenarios
- one end-to-end capstone with stress tests
- two non-overlapping held-out 63-question readiness forms

## Material model

validation/architect/knowledge_ontology.json is generated from the source material and links:

domain → official objective → finer guidance → decision rule / failure mode → trap family → case family / capstone → questions → held-out evidence → sources

Build it with:

~~~bash
python3 utils/build_knowledge_ontology.py
~~~

The source hierarchy is:

1. official CCAR-F / CCAR-P exam guides;
2. current Anthropic / Claude documentation;
3. official prep paths;
4. candidate reports as calibration evidence only;
5. community repositories as comparison benchmarks only.

See validation/architect/source_matrix.json, validation/architect/question_evidence.json, validation/architect/external_evidence.md, and validation/architect/official_baseline.json. Domain-level source coverage is not enough for changing product behavior: every scored correct answer flagged as product-sensitive must also have a question-level first-party evidence mapping. The mapping is an audit trail, not automatic proof; if current first-party pages conflict, the disputed exact claim is removed or rewritten into a durable architectural decision.

## Quality gates

~~~bash
python3 validation/architect/validate_course.py
python3 validation/architect/judgment/validate_judgment.py
python3 validation/architect/validate_redteam.py
python3 validation/architect/validate_stress.py
python3 validation/architect/validate_transfer.py
python3 validation/architect/validate_robustness.py
python3 validation/architect/validate_learnability.py
python3 validation/architect/lint_slop.py
node utils/test_exam_engine.mjs
node utils/test_exam_render.mjs
node utils/test_scenario_exam.mjs
python3 utils/test_readiness_manifest.py
~~~

For local execution without a project Python environment, use `uv run --no-project python <script>` or `uv run --no-project node <script>` (with Node available).

Additional diagnostics (reported separately from the 70 release gates):

~~~bash
uv run --no-project python validation/architect/audit_training_generalization.py
uv run --no-project python validation/architect/audit_scenario_content.py
~~~

These checks estimate answer-style shortcuts when training excludes an entire objective or an entire scenario family, including an options-only ablation. They flag review priorities rather than claiming external exam validity. The scenario case packs approximate the official domain mix; the fixed weighted practice and readiness forms retain the exact integer draw.

The Architect corpus is guarded by seven independent ten-lens batteries (70 validators total). The core ten cover official blueprint exactness, provenance, format fidelity, objective coverage, answer-key defensibility, distractor quality, explanation quality, scenario transfer, duplication/balance, and learning methodology. The judgment ten stress decision hinges, one-best-answer quality, transfer, feedback, and readiness integrity. The adversarial red-team ten attack held-out semantic leakage, blind surface-only key prediction, lexical answer markers, thin scenarios, option-axis incoherence, readiness difficulty drift, repeated templates, assessment isolation, evidence concentration, and low-diversity objective practice. The semantic-stress ten attack global and same-objective strategy priors, multiple-response key reconstruction, one-strategy objective memorization, operator monoculture, missing boundary contrasts, cross-key contradictions, explanation drift, held-out objective-mix drift, literal Decision-Map matching, and missing strategy reversals. The transfer-stress ten attack question-only solving, memorized correct-answer phrasing, recurring distractor templates, missing competing-constraint cases, decorative FIRST/NEXT/root-cause operators, generic rationales, Foundation-to-Professional duplication, missing Professional complexity lift, unsupported held-out concepts, and option-order dependence. The robustness-stress ten attack objective-conditioned answer-position priors, MR key-set priors, negative-stem traps, epistemic-style cues, conceptual siblings across held-out forms, easy-tail concentration, same-domain difficulty drift, decision-rule/trap-family form imbalance, and semantically redundant MR options. The learnability-stress ten attack thin objective practice, held-out pressure that exceeds training exposure, repeated question operators, incomplete teaching blocks, under-explained distractors, ungrounded keyed rationales, feedback parroting, Foundation-to-Professional reasoning discontinuity, insufficient diverse transfer analogues, and extreme objective-level difficulty cliffs. Key defensibility rejects compound volatile implementation claims in correct answers and requires every remaining product-sensitive key to match a current first-party question-level evidence entry. Missing, stale, mismatched, non-first-party, or orphaned evidence mappings fail the gate.

The anti-slop lint separately checks duplicate/repeated stems, repeated lead-ins, meta-answer options, lexical giveaways, absolute-word asymmetry, answer-position balance, and correct-option length cues. Hard leaks fail the gate; weaker heuristics are emitted as a review queue instead of being silently accepted.\n\nA separate manual editorial audit lives at `validation/architect/editorial_audit.md`. It blind-reviewed a stratified sample before inspecting stored keys, reviewed all held-out material for teach-before-test failures, checked mutable product claims against the exact first-party product surface, and removed product/version trivia where it did not serve the official architecture objective. The deterministic suites remain regression gates for changes discovered by that audit; they are not treated as substitutes for editorial or real-learner validation.

## Build

~~~bash
python3 utils/build_readiness_sets.py
python3 utils/build_exam_html.py
python3 utils/validate_professional_bank.py
python3 utils/build_professional_exam.py
python3 utils/build_cheatsheet.py
python3 utils/build_knowledge_ontology.py

node utils/test_exam_engine.mjs
node utils/test_exam_render.mjs
node scripts/build-pages.mjs
node scripts/minify-docs.mjs
~~~

The static site is written to docs/. Readiness manifests pin form membership: ordinary rebuilds refresh metadata but never silently move a question between training and held-out forms. Changing assessment membership requires an explicit reviewed manifest update.

## Main source layout

| Area | Foundation | Professional |
|---|---|---|
| Guide | ccaf/guide_en.md | ccap/guide_en.md |
| Official blueprint | ccaf/data/blueprint.json | ccap/data/objectives.json |
| Practice questions | ccaf/data/imported_en.json, ccaf/data/multi_en.json | ccap/data/questions.json |
| Guidance | ccaf/data/objective_guidance.json | ccap/data/objective_guidance.json |
| Held-out sets | ccaf/data/readiness_ids.json | ccap/data/readiness_ids.json |
| Practical transfer | ccaf/data/scenario_cases.json + labs | ccap/data/capstone.json |
| Official snapshot | ccaf/sources/architect-foundations-exam-guide.pdf | ccap/sources/architect-professional-exam-guide.pdf |

## Provenance

This repository started from the Ravn-curated ravnhq/claude-certified-architect code and study corpus and retains that upstream history. The current Architect training flow, EN/RU interface, task-statement mastery, self-explanation loop, spaced weak-spot review, hands-on labs, held-out readiness sets, Professional capstone, external evidence audit, ontology, and validation gates are later adaptations.

Practice material is unofficial and is not live exam content. When training material conflicts with the current official exam guide or Anthropic documentation, the official source wins.
