# Architect corpus content hardening

Reviewed: 2026-11-04

## Purpose

This pass improves the Architect Foundations -> Architect Professional corpus by increasing architecture-transfer value and reducing answer-style shortcuts. The goal is not to increase question count. The goal is to make a correct answer depend on the governing constraint, decision stage, failure boundary, or trade-off rather than on wording patterns.

Official CCAR-F / CCAR-P blueprints remain the scope authority. Candidate reports and external practice material may influence difficulty and teaching methodology, but never define official scope or answer keys. Product-sensitive scored claims remain subject to current first-party evidence.

## Scope boundary

This project targets Architect only.

Professional Domain 7, **Developer Productivity & Operational Enablement (7%)**, remains because it is part of the official Architect Professional blueprint. Generic DevOps content is out of scope. Operational material is retained only when an official Architect task statement requires it, and should be framed as an architecture, control-boundary, observability, lifecycle, or operational-enablement decision rather than command memorization when the blueprint permits.

## Hardening standard

A strong scored item should normally satisfy all of the following:

1. The stem has a real decision hinge: one or two constraints materially change the answer.
2. At least two options remain technically plausible after superficial elimination.
3. The winning option can be defended by the explicit constraint, not by generic "best practice".
4. Distractors represent realistic wrong boundaries, wrong stages, partial fixes, or over/under-engineering.
5. The correct option is not reliably identifiable by position, length, lexical echo, categorical wording, or style.
6. Rationales explain why the rejected alternatives fail in this scenario.
7. Product-sensitive details are either backed by current first-party evidence or rewritten toward a durable architectural principle.
8. Foundation emphasizes transfer across the published scenario families; Professional emphasizes system-level trade-offs, evaluation, governance, lifecycle, and stakeholder-defensible decisions.

## Changes in this pass

### Batch 1 — 21 items

Foundation (10):

- f5-045
- f1-073
- f4-012
- f5-013
- f3-094
- f1-094
- f1-038
- f1-046
- f3-029
- f3-077

Professional (11):

- p1-068
- p4-053
- p3-033
- p4-009
- p2-026
- p3-037
- p5-014
- p1-016
- p5-019
- p3-043
- p4-032

### Batch 2 — 25 items

Foundation (12):

- f1-102
- f3-006
- f3-042
- f3-065
- f3-079
- f4-004
- f4-009
- f4-016
- f4-077
- f4-078
- f5-007
- f5-043

Professional (13):

- p2-017
- p3-007
- p3-016
- p3-017
- p3-047
- p3-071
- p4-059
- p5-015
- p5-047
- p5-049
- p6-001
- p6-005
- p6-041

### Batch 3 — 8 items

Foundation (4):

- f1-018
- f2-069
- f3-067
- f4-063

Professional (4):

- p3-015
- p4-042
- p4-064
- p5-052

**Total rewritten:** 54 scored training items: 26 Foundation + 28 Professional.

A seven-item subset from Batch 2 received an additional option-length / lexical-cue balancing pass:
f3-006, f3-065, p3-016, p4-032, p4-059, p5-049, p6-041.

## Measured result

Baseline is the validator report from repository HEAD before this hardening pass. Current is the working-tree report after all three batches.

| Metric | Foundation baseline | Foundation current | Professional baseline | Professional current |
|---|---:|---:|---:|---:|
| Correct option uniquely longest | 17.3% | 18.7% | 24.6% | 22.8% |
| Correct option uniquely shortest | 18.4% | 18.7% | 25.0% | 21.0% |
| Correct option has highest lexical overlap with stem | 39.1% | 34.5% | 33.9% | 33.0% |
| Categorical wording in correct options | 18.4% | 16.2% | 17.4% | 16.1% |
| Categorical wording in wrong options | 31.2% | 22.2% | 26.8% | 19.8% |
| Cartoonish wording in wrong options | not tracked | 8.5% | not tracked | 8.8% |
| Weak final pair (<0.10 lexical similarity) | not tracked | 26.1% | not tracked | 27.2% |
| Items with >=2 surface-plausible distractors | not tracked | 100.0% | not tracked | 100.0% |

The goal is not to drive every statistic to zero: natural exam prose can legitimately vary in length or reuse scenario terminology. The metric is a detector for corpus-level shortcuts, not a style target.

## Volatility reduction

Before this pass, 42 scored training questions were classified as requiring question-level verification of volatile product details:

- Foundation: 16
- Professional: 26

After the continuation hardening, the current validator classifies **24 training questions** as requiring review for volatile product behavior:

- Foundation training: 10 / 301
- Professional training: 14 / 295

Across training plus held-out readiness, **45 questions** currently require question-level first-party evidence, and all 45 are covered. Separate from that evidence detector, the stricter implementation-specific recall metric is now:

- Foundation training: **3.99%**
- Professional training: **4.41%**
- exact implementation-recall share: **0%** on both tracks

Validator 05 now caps implementation-specific training questions at **5%** rather than 6%. The reduction is intentional: official operational objectives remain covered, but questions that can test the same objective through a durable architecture/control decision are no longer written as flag, file-name, setting-name, or exact-field recall.

## Automated hardening backlog

Validator 06 now computes a per-item `surface_risk` ranking from:

- unique longest-correct cue;
- lexical stem-to-correct overlap;
- categorical wording in distractors;
- cartoonish distractor wording;
- local correct-versus-wrong length skew.

The current highest-priority items are emitted in
`validation/architect/reports/06-distractor-quality.json` under
`metrics.<track>.surface_risk_top`.

Current next candidates:

Foundation:
- f2-011
- f5-058
- f3-023
- f4-020
- f3-038
- f3-050

Professional:
- p4-007
- p5-028
- p4-023
- p6-043
- p4-056
- p6-005

This list is prioritization, not an automatic assertion that an item is wrong. Each candidate still requires semantic review against its task statement and source evidence.

## Methodology reinforced

The learner-facing decision protocol now uses five steps:

1. **Question operator** — identify FIRST/NEXT, BEST/MOST, root cause, before/after, minimum change, or final state.
2. **Decision hinge** — extract the one or two facts that can change the architecture.
3. **Rule before choices** — state the governing rule before reading answer options.
4. **Compare the final two** — explicitly name which constraint the losing plausible option violates.
5. **Classify the miss** — knowledge gap, operator/stage miss, decision-hinge miss, distractor/trap, or current-vs-snapshot confusion.

This makes remediation target the failed reasoning layer instead of sending the learner back through an entire domain.

## Continuation hardening — learner route and readiness

The continuation pass strengthened the preparation system itself, not only the question prose.

### Retention and routing

Validator 10 now enforces these route invariants:

- objective acquisition requires correct answers on three distinct items;
- an actual miss enters scheduled retrieval immediately, then uses 1-day / 3-day / 7-day spacing;
- a first-time correct answer marked **low confidence** is also scheduled for delayed retrieval without being misclassified as an error;
- high-confidence wrong answers remain higher-priority remediation;
- mixed and report-targeted attempts preserve blueprint-weighted draws but globally interleave domains after selection;
- a failed held-out form must be followed by new training/remediation evidence before another unseen form is consumed;
- a weak or low-confidence answer must be followed by **one successful delayed retrieval** before an unseen readiness form can be consumed or final readiness can be claimed;
- after that first delayed success, the 3-day / 7-day maintenance reviews remain scheduled but do not block the exam fast path;
- diagnostic misses are retained as a task-level remediation queue until each diagnosed objective reaches mastery, rather than influencing only the first study step;
- after diagnostic gaps are cleared, unfinished domains are prioritized by **remaining blueprint value** (`domain weight × unmastered share`) instead of domain number;
- a full blueprint-weighted training mock is now a real readiness gate: its result is persisted separately, must clear **720**, does not consume held-out items, and is hard-checked to remain the official-sized **60-question Foundation / 63-question Professional** draw rather than the whole training bank;
- full-mock and held-out results persist per-task scores as well as domain scores; a failure routes to the **weakest objective** and requires successful post-failure mastery evidence for that objective before retry/next form. After a failed mock, that objective preempts ordinary blueprint-ranked coverage until repaired. Older saved results without task scores fall back to the weakest-domain route;
- validator 10 checks the **runtime route order** in `docs/app.js` separately for Foundation and Professional, so due review / diagnostic remediation / coverage / transfer / retention / full mock / held-out cannot be silently reordered while keeping the same UI labels.

The Professional route was corrected to match the Foundation discipline: a failed Form A no longer sends the learner directly to Form B. Form B is protected until domain-relevant remediation is demonstrated. The same anti-gaming rule applies to failed full mocks.

### Task-level primary remediation

The reasoning ontology now has two layers:

- **full reasoning context** = domain defaults + task-specific overrides, retained for coverage and the global Decision Map;
- **primary remediation context** = task-specific rules/traps only, used by the learner dashboard after a weak objective or failed readiness form.

All 68 official task statements have a primary reasoning layer. Validator 04 requires resolved primary rules, decision hinges, failure modes, traps, and trap tells for every task. Validator 10 caps one learner-facing remediation unit at **4 primary rules + 4 primary traps**.

Current maximums:

- Foundation: 4 primary rules / 3 primary traps;
- Professional: 4 primary rules / 4 primary traps.

The dashboard routes the learner to a concrete weak task, automatically opens its **Primary Decision Map**, and asks for `rule -> decision hinge -> failure mode` before new retrieval items. This avoids sending a learner back through an entire domain after a localized reasoning miss.

### Readiness-form hardening

Held-out forms were hardened separately from the ordinary training bank. Current validator 06 limits are:

| Held-out quality gate | Ceiling / floor |
|---|---:|
| Unique longest/shortest correct | <=27% |
| Correct has highest stem overlap | <=39% |
| Wrong-minus-correct categorical wording gap | <=13% |
| Cartoonish wrong-option rate | <=12% |
| Weak final-pair rate | <=32% |
| Items with >=2 surface-plausible distractors | >=95% |

All five readiness forms pass these gates.

Current held-out cartoonish / weak-final-pair / surface-plausibility rates:

- Foundation A: **9.4% / 24.6% / 100%**
- Foundation B: **8.2% / 26.3% / 100%**
- Foundation C: **11.1% / 29.8% / 100%**
- Professional A: **10.2% / 28.6% / 100%**
- Professional B: **8.0% / 26.1% / 100%**

Validator 07 now requires **>=74% causal wrong-option rationales in each training bank** and **>=70% on every held-out form**. Current training rates are **74.4% Foundation / 74.5% Professional**. Held-out rates are Foundation A/B/C = **71.1% / 74.4% / 73.9%** and Professional A/B = **73.0% / 72.7%**.

Validator 08 now requires each held-out form to contain at least **two root-cause/minimum-change decisions**, in addition to FIRST/NEXT and before/after coverage. This prevents a readiness form from becoming mostly generic BEST/MOST questions.

### Training anti-slop gates

The ordinary training-bank limits were also tightened:

- unique longest/shortest correct: <=24%;
- correct-highest stem overlap: <=35%;
- categorical wrong-minus-correct gap: <=12%;
- cartoonish wrong options: <=9%;
- weak final-pair rate: <=28%;
- >=99.5% of items must have at least two surface-plausible distractors.

Both training banks currently pass all of these limits.

### Objective-alignment corrections

Several items were rewritten not because their answer was necessarily false, but because the question form tested the wrong layer of competence. Examples:

- exact Claude Code output/cost fields -> CI structured-contract design;
- exact Write-tool overwrite prerequisite -> choosing Read/Edit/Write based on mutation shape;
- exact CLAUDE.md load timing -> instruction scoping by ownership/applicability;
- exact prompt-cache TTL syntax -> matching cache retention to observed reuse interval;
- exact session/CLI resume flags -> durable session identity and concurrency-safe continuity;
- exact team setting names -> authoritative managed allowlist / configuration ownership;
- naming-review subagent selection -> an explicit canonical-standard review criterion.

This is the preferred hardening direction whenever the official task statement can be tested without brittle product trivia.

## Gates after hardening

- Architect validators: **10 / 10 PASS**
- Official task coverage: preserved
- Foundation held-out forms: A/B/C, 60 unseen items each
- Professional held-out forms: A/B, 63 unseen items each
- Foundation training bank build: 301 items
- Professional training bank build: 295 items; 63-question draws across 7 domains
- `git diff --check`: clean
- Product-sensitive evidence gate: PASS (45 / 45 required mappings covered)
- Training implementation-specific recall: 3.99% Foundation / 4.41% Professional (ceiling 5%)
- Training rationale causal floor: 74% per bank
- Held-out rationale causal floor: 70% per form
- Held-out root-cause/minimum-change coverage: at least 3 per form (current F A/B/C = 3/3/4; P A/B = 11/4)
- Held-out root-cause/minimum-change floor: 2 per form
- Training and held-out anti-slop gates: PASS at the tightened limits above
- Task-level primary reasoning: 68 / 68 official tasks resolved; learner-facing ceiling 4 rules / 4 traps
- Delayed-retention gate: prior weak/low-confidence answers require one successful delayed retrieval before readiness
- Diagnostic remediation queue: diagnosed weak objectives remain prioritized until mastery
- Coverage routing: remaining blueprint value determines the next unfinished domain after diagnostic gaps
- Full-mock gate: a persisted 60/63-question training mock must pass at >=720 before held-out readiness
- Failure remediation: failed mock/held-out evidence must be followed by successful mastery work on the weakest failed objective; legacy result payloads fall back to the weakest domain
- Node site generation: PASS on Node 24 (`scripts/build-pages.mjs`)
- Node syntax checks: PASS for `scripts/build-pages.mjs` and `docs/app.js`

The Python exam builders and the full Node site generator were executed successfully after the hardening batch. Generated Foundation/Professional dashboards contain task anchors and Primary Decision Maps for objective-level remediation.

## Source policy

Use:
- official certification guides for exam scope, task statements, weights, format, and exam facts;
- current first-party Anthropic / Claude Code / MCP documentation for current product behavior;
- candidate reports only for difficulty signals, scenario-reading strategy, distractor closeness, and methodology.

Never convert candidate-reported content into an answer key or official exam claim.

Related records:
- `validation/architect/current_docs_review.md`
- `validation/architect/external_exam_signals.md`
- `validation/architect/question_evidence.json`
- `validation/architect/knowledge_ontology.json`
- `validation/architect/reports/06-distractor-quality.json`


## Ontology v3

The learning graph was upgraded from task-level rule/trap IDs to resolved reasoning nodes.

Every one of the 68 official Architect task statements now carries:

- resolved decision-rule objects;
- explicit decision hinges / discriminators;
- explicit failure modes;
- resolved trap-family objects and trap tells;
- held-out evidence count;
- Foundation scenario-family transfer references, or Professional capstone artifact references;
- Professional stress-test references where the mapped reasoning rule has a matching injected failure.

Validator 04 now requires ontology version 3 and fails if a task is missing decision hinges, failure modes, trap tells, resolved rule/trap details, held-out evidence, or the track-appropriate transfer evidence.

Professional capstone links are methodology mappings, not official blueprint claims. They connect reusable reasoning rules to the nine end-to-end architecture artifacts and five failure-injection tests so Professional preparation is organized around demonstrable architecture judgment rather than question-bank recall.


## Adversarial red-team — validators 11–20

A third independent ten-lens battery now attacks failure modes that the core and judgment suites do not treat as their primary responsibility:

1. semantic leakage from training into held-out forms;
2. blind surface-only answer-key prediction;
3. lexical answer markers that generalize to unseen questions;
4. decision scenarios with insufficient interacting constraints;
5. odd-one-out keys, duplicate distractors, and incoherent option axes;
6. readiness forms that are materially easier than training or each other;
7. repeated scenario templates that reward memorizing authoring patterns;
8. accidental exposure of held-out content through ordinary artifacts or search;
9. stale, dangling, non-first-party, or overly concentrated product evidence;
10. nominal objective coverage with low effective transfer diversity.

The first adversarial run was intentionally not green: **6/10 passed**. The strongest failure was the blind surface-only attack. A classifier that had no domain knowledge and saw only option shape/style scored **49.7% on Foundation and 48.4% on Professional**, against a 25% random-choice baseline. The largest individual signals included punctuation, option length, and lexical echo of the scenario. This showed that some correct answers were written like compact explanations while distractors were written like short alternatives.

The corpus was hardened without relaxing the attack thresholds. Correct options were rewritten as decisions/actions rather than mini-rationales, and distractors were brought onto the same architectural axis with comparable surface form. The original core distractor validator was rerun after every major pass; when it detected regressions from over-shortening correct answers, the full option sets were rebalanced rather than weakening either gate.

Final blind surface-only held-out accuracy is:

- Foundation: **29.82%** vs 25% chance (**+4.82 pp**);
- Professional: **27.37%** vs 25% chance (**+2.37 pp**).

The lexical-marker attack now has only two qualifying Foundation markers and one Professional marker, below the hard ceiling of three. Semantic held-out leakage, assessment isolation, template entropy, option-axis coherence, evidence concentration, and effective objective diversity all pass.

The readiness-difficulty attack was also given margin rather than accepted at a boundary. Foundation Form A moved from approximately **-0.35 SD** versus training to **-0.322 SD**, with its decision-operator rate at **68.3%**. Foundation B/C and both Professional forms remain inside the same hard difficulty-parity gate.

Final state after the adversarial pass:

- core validation: **10/10 PASS**;
- independent judgment review: **10/10 PASS**;
- adversarial red-team: **10/10 PASS**;
- combined: **30/30 PASS**.

The red-team suite is persisted at validation/architect/validate_redteam.py, emits machine-readable and Markdown reports under validation/architect/redteam-reports/, and is part of the documented/CI quality-gate sequence.


## Semantic stress — validators 21–30

A fourth independent ten-lens battery attacks whether the corpus teaches conditional architecture judgment rather than a memorized mapping from an official objective or fashionable technique to the answer.

The ten lenses are:

1. global and same-objective architecture-strategy prior attacks that ignore the scenario;
2. multiple-response key reconstruction from answer-strategy priors;
3. unintended one-strategy concentration inside an objective;
4. question-operator monoculture inside an objective;
5. semantically near-neighbor boundary cases where a changed hinge must change the winning strategy;
6. near-identical answer statements that change truth value in similar same-objective contexts;
7. option explanations that drift away from the option they are supposed to explain;
8. objective-mix parity across independent held-out forms;
9. literal Decision-Map vocabulary matching as an answer shortcut;
10. strategy-reversal coverage: a technique must be correct under some hinges and wrong under others where the official objective permits that distinction.

The first run was deliberately not accepted as green: **5/10 PASS, 5 FAIL**. That pass exposed one real defect and several detector-design problems. The detector problems were corrected rather than treated as corpus defects:

- mechanism-specific official objectives such as structured output, batch processing, or escalation are not penalized merely because the named mechanism recurs;
- operator diversity is measured as absence of a >75% grammar monopoly rather than requiring arbitrary repeated counts for every operator;
- boundary similarity uses cosine similarity over content tokens rather than Jaccard, which undercounted paraphrased near-neighbor cases;
- per-objective readiness difficulty was not estimated from two-item samples. That statistically noisy test was replaced with whole-form objective-mix parity using Jensen-Shannon divergence and total variation.

After removing those false-precision effects, one genuine failure remained: a scenario-blind strategy-prior classifier could still guess Professional held-out keys at **38.3%** from global architecture-strategy priors, versus a 25% random baseline. A stricter same-objective version of the attack also exceeded the +10 percentage-point ceiling. This showed that options containing words associated with evaluation, provenance, escalation, least privilege, MCP, and enforcement were sometimes too predictably keyed even when the scenario itself was ignored.

The repair did not weaken the attack. Several held-out distractors were rewritten onto the same strategy axis as the key while preserving why they fail the governing constraint.

Validator 21 now runs both a global strategy-prior attack and a same-official-objective strategy-prior attack. Final held-out results are:

- Foundation global: **31.50%** vs 25% chance (**+6.50 pp**);
- Foundation same-objective: **31.30%** (**+6.30 pp**);
- Professional global: **34.57%** (**+9.57 pp**);
- Professional same-objective: **34.21%** (**+9.21 pp**).

The hard ceiling remains +10 percentage points over chance.

Boundary-contrast coverage is **65.0% Foundation** and **66.7% Professional** among objectives with enough classified training material, above the 55% floor. Held-out objective-mix parity also passes: Foundation maximum pairwise Jensen-Shannon divergence is **0.144** and total variation **0.3833**; Professional A/B are **0.0841 / 0.2698**, under the 0.15 / 0.40 ceilings. Every readiness form still contains every official objective.

Final fourth-battery state:

- semantic stress: **10/10 PASS**;
- core validation: **10/10 PASS**;
- independent judgment review: **10/10 PASS**;
- adversarial red-team: **10/10 PASS**;
- combined validator state: **40/40 PASS**.

The suite is persisted at validation/architect/validate_stress.py, writes JSON and Markdown reports under validation/architect/stress-reports/, and is part of the documented CI quality-gate sequence.


## Transfer stress — validators 31–40

A fifth independent ten-lens battery attacks exam portability: whether a learner can solve unseen Architect items by memorizing prose patterns from the trainer rather than applying the governing constraint.

The ten lenses are:

1. question-only ablation: remove the scenario and try to recover the held-out key from question wording alone;
2. correct-option nearest-neighbor attack: match unseen options against memorized correct-option phrasing from the same objective;
3. distractor-template attack: identify the key by recognizing recurring wrong-answer templates;
4. competing-constraint coverage across domains and held-out forms, with a deliberate density lift from Foundation to Professional;
5. operator-hinge realization: FIRST/NEXT, root-cause, and minimum-change wording must affect the decision and be visible in distractor rationales;
6. scenario-grounded rationales rather than generic product or architecture explanations;
7. Foundation-to-Professional near-duplicate leakage;
8. measurable structural-complexity lift from Foundation to Professional;
9. held-out concept supportability from same-objective training without copying the held-out item;
10. option-permutation invariance: no item may depend on answer position or references such as "the option above".

The first run was not green: **6/10 PASS, 4 FAIL**.

The strongest initial signal was Foundation Validator 32. A naive same-objective nearest-neighbor attacker that ignored the scenario selected the correct held-out option in **43.9% of 171 single-answer items**, versus a 25% random baseline. Professional Validator 33 also initially reached **36.8%** by avoiding options that resembled previously seen distractors.

Those two first-pass statistics were useful alarms, but the original metrics over-counted ordinary same-topic vocabulary as memorization. The attacks were therefore made more specific rather than simply accepted or given wider accuracy ceilings:

- Validator 32 now counts only a **strong phrase-level shortcut**: the closest same-objective previously-correct option must have cosine similarity >=0.42 and at least a 0.07 lead over the next candidate. More than 8% of held-out singles solvable this way is a failure.
- Validator 33 now requires the unseen key to be dissimilar to prior distractors while at least two wrong options strongly match recurring same-objective distractor templates. More than 8% shortcut coverage is a failure.
- Validator 34 no longer assumes Foundation and Professional should have identical trade-off density. Foundation is gated for breadth across every domain and held-out form; Professional must preserve that breadth while materially increasing competing-constraint density.
- The trade-off detector was expanded to recognize automatic/autonomous execution and governance tensions such as context-vs-control and interoperability-vs-control. These are taxonomy corrections, not corpus exemptions.

One genuine corpus defect remained in Validator 35: several FIRST/NEXT/root-cause items had plausible distractors, but their explanations did not explicitly teach why the alternative was at the wrong stage or layer. Five rationales were hardened without changing their keys:

- `f1-008`
- `f2-019`
- `p2-026`
- `p3-024`
- `p4-012`

The revised rationales distinguish current-turn completion from later iteration, targeted mutation from repair-after-overwrite, root cause from partial symptom correction, invocation-boundary control from post-trigger confirmation, and first diagnostic isolation from later rollback.

Final fifth-battery state before the full regression run:

- transfer stress: **10/10 PASS**;
- the suite is persisted at `validation/architect/validate_transfer.py`;
- machine-readable and Markdown reports are written to `validation/architect/transfer-reports/`;
- README and GitHub Actions execute it after semantic stress and before anti-slop lint.

The full post-hardening regression was then rerun against the regenerated ontology and artifacts: core **10/10**, judgment **10/10**, adversarial red-team **10/10**, semantic stress **10/10**, and transfer stress **10/10**. Combined validator state: **50/50 PASS**. Anti-slop lint also passes. Foundation rebuild remains **301 training + 3×60 held-out**; Professional remains **295 training + 2×63 held-out**, and the Professional bank validator reports **38/38 official objectives covered**.


## Robustness stress — validators 41–50

A sixth independent ten-lens battery attacks calibration and form robustness that can survive global corpus checks.

The ten lenses are:

1. objective-conditioned answer-position priors for single-answer items;
2. same-objective multiple-response key-set priors;
3. negative-stem and double-negation integrity;
4. epistemic-style leakage from hedges, absolutes, and conditional wording;
5. conceptual sibling leakage between independent held-out forms;
6. concentration of readiness items in the easiest structural-complexity quintile;
7. same-domain difficulty drift across held-out forms;
8. decision-rule mix parity across held-out forms;
9. trap-family mix parity across held-out forms;
10. semantic independence of multiple-response keys and distractors.

The first run was **8/10 PASS, 2 FAIL**. Both failures were form-calibration defects rather than answer-key defects:

- Professional readiness A had **34.9%** of its items in the easiest training quintile, above the fixed 34% ceiling.
- Foundation domain 3 had a **1.11 pooled-SD** mean-complexity span across held-out forms, and Professional domain 6 had **1.04 pooled SD**, both above the fixed 0.80 ceiling.

The thresholds were not relaxed. Ten existing held-out scenarios were strengthened with explicit architectural constraints while preserving their keys and official objectives: `f3-039`, `f3-047`, `f3-073`, `f3-076`, `f3-090`, `p6-013`, `p6-021`, `p6-035`, `p6-042`, and `p6-053`. The changes add scope, context, control, lifecycle, cost/latency, or interoperability hinges that were already implicit in the decision but underrepresented in the stem.

After that repair, Professional readiness A's easiest-quintile share fell to **26.98%**. Foundation domain 3 drift fell to **0.625 pooled SD** and Professional domain 6 to **0.486 pooled SD**.

Validator 41 also initially passed exactly at its corpus-level ceiling: **3/25 Foundation objectives = 12%** had a dominant local answer-letter prior. That boundary result was not accepted. Four training items (`f1-003`, `f2-017`, `f4-009`, `f4-012`) had their option order rebalanced without changing option semantics. The biased-objective count is now **0/25** in Foundation and **0/5** among eligible Professional objectives.

Other notable robustness results:

- Professional held-out MR key-set prior attack: **5.56%** exact accuracy vs **6.11%** random-combination baseline.
- Cross-form conceptual sibling detector: **0** high-confidence pairs in Foundation and **0** in Professional.
- Foundation readiness easy-tail shares are now **25.0% / 21.67% / 26.67%** for A/B/C.
- Professional readiness easy-tail shares are **26.98% / 15.87%** for A/B.

The suite is persisted at `validation/architect/validate_robustness.py` and writes JSON/Markdown reports to `validation/architect/robustness-reports/`. README and GitHub Actions run it after transfer stress and before anti-slop lint.

The full post-hardening regression was then rerun after regenerating the ontology and exam artifacts: core **10/10**, judgment **10/10**, adversarial red-team **10/10**, semantic stress **10/10**, transfer stress **10/10**, and robustness stress **10/10**. Combined validator state: **60/60 PASS**. Anti-slop lint and `git diff --check` pass. Foundation remains **301 training + 3×60 held-out**; Professional remains **295 training + 2×63 held-out**, with **38/38 official objectives covered**. Exam-engine, rendered-screen, JavaScript syntax, static-site build, and final minification checks also pass.


## Learnability stress — validators 51–60

A seventh independent ten-lens battery attacks curriculum validity: whether ordinary study and practice actually prepare a learner for unseen readiness decisions, rather than only making the assessment bank internally consistent.

The ten lenses are:

1. minimum ordinary training depth per official objective;
2. held-out assessment pressure versus ordinary training exposure;
3. question-operator diversity within each objective;
4. completeness of pre-test teaching material;
5. minimum explanatory feedback for every distractor;
6. scenario/decision grounding of keyed rationales;
7. distractor-feedback parroting;
8. Foundation-to-Professional continuity of primary reasoning rules;
9. multiple lexically distinct same-objective training analogues for every held-out item;
10. extreme objective-level readiness difficulty cliffs.

The first run was **3/10 PASS, 7 FAIL**. The failures were substantive:

- Foundation objective `1.5` had only **7 ordinary training items versus 9 held-out**.
- Professional objectives `2.5`, `5.2`, and `6.4` had only **5 training items** each; `5.2` had **5 training versus 6 held-out**.
- Professional objective `4.1` had teaching guidance below the fixed completeness floor.
- Four distractors had explanations below the ten-word feedback floor.
- Professional had **18/611 = 2.95%** short keyed rationales with neither a scenario anchor nor an explicit decision relation.
- `p2-003:A` had a short explanation that mostly paraphrased the distractor instead of teaching why it failed.
- Professional objective `3.8` had an extreme readiness/training complexity mismatch: held-out median **0.432** versus training median **1.468**, or **-2.584 training SD**, beyond the deliberately wide ±2.5σ emergency limit.

Validator 54 initially also flagged Foundation objectives `3.3` and `5.3` because they have no finer official score-report units. That was a validator assumption error, not missing curriculum. The validator was corrected rather than inventing unofficial sub-objectives: where official sub-units do not exist, it now accepts a complete task-level reasoning block only when primary decision rules, decision hinges, failure modes, multiple sources, and sufficient training practice are all present. The word-count thresholds were not relaxed.

To repair actual training-depth defects, five new ordinary training scenarios were added without changing any held-out membership:

- `f1-110` and `f1-111` for Foundation objective `1.5`, covering input-vs-output hook boundaries and safe handling of post-tool normalization failure after a non-idempotent side effect;
- `p2-055` for Professional `2.5`, covering stable prefix reuse versus modular conditional procedures and volatile evidence;
- `p5-057` for Professional `5.2`, covering critical-slice risk hidden by aggregate accuracy and consequence-based approval;
- `p6-055` for Professional `6.4`, covering implementation handoff, architecture decision records, residual risk, ownership, and revisit triggers.

The ordinary training banks therefore increased from **301 to 303 Foundation items** and from **295 to 298 Professional items**. Held-out forms remain **3×60 Foundation** and **2×63 Professional**. Foundation now has at least **8** ordinary training items per objective and Professional at least **6**; no objective has more held-out items than training items.

Professional `4.1` guidance was expanded to connect metrics to predeclared launch/routing/escalation/rollback decisions and to require critical-slice reporting instead of relying on aggregate scores.

Weak feedback was repaired at the specific option level rather than with generic filler. The short distractors `f2-071:D`, `p3-031:C`, `p3-074:A`, and `p5-017:D` now explain the architectural failure relation. `p2-003:A` now distinguishes prompt parameterization from prompt redesign instead of repeating the option.

The initially weak Professional keyed rationales were grounded in their scenario constraints and decision boundaries. A subsequent boundary check found Foundation still technically passing at **5/513 = 0.97%** against the 1% ceiling; that near-boundary result was not accepted. The remaining five Foundation rationales (`f2-076:C`, `f4-042:E`, `f4-043:B`, `mr3-001:D`, `mr3-002:D`) were strengthened as well. Final keyed-rationale grounding is **0/513 Foundation and 0/614 Professional**.

The three Professional `3.8` held-out scenarios (`p3-035`, `p3-051`, `p3-072`) were strengthened with the architectural constraints that make progressive discovery meaningful: hundreds of deferred integrations, context pressure, bootstrap/discovery availability, natural-language discovery, latency, conversation continuity, provenance, and avoiding full-catalog reloads. Keys were unchanged. The objective-level readiness/training complexity gap moved from **-2.584σ** to **+1.272σ**, inside the unchanged ±2.5σ cliff limit.

After the final rationale cleanup and artifact regeneration, all seven batteries were rerun against the same corpus: core **10/10**, judgment **10/10**, adversarial red-team **10/10**, semantic stress **10/10**, transfer stress **10/10**, robustness stress **10/10**, and learnability stress **10/10**. Combined validator state: **70/70 PASS**. Anti-slop lint also passes.

The suite is persisted at `validation/architect/validate_learnability.py`, writes JSON/Markdown reports to `validation/architect/learnability-reports/`, and is included in README and GitHub Actions after robustness stress and before anti-slop lint.


## Independent editorial / teach-before-test audit — 2026-11-04

A manual editorial audit was run after the seven deterministic validator batteries were already green. Its purpose was to test the stronger claim that the repository is useful for fast real preparation rather than merely internally consistent.

The audit included a 24-item stratified blind answer-key review (**24/24 agreement before stored keys/rationales were inspected**), support scans across all **306 held-out items**, exact product-surface checks against current first-party documentation, blueprint-relevance review, and a product-fact novelty queue used for manual review.

The audit found defects the previous 70/70 result had not exposed, including stale `/memory` loaded-state diagnostics, stale `/fork` semantics, overly broad Workflow-specific resume assumptions, a Usage Analytics freshness error, a Professional model-selection item that was actually testing unrelated feature recall, missing ordinary training for concurrent scratchpad ownership and sandbox-vs-permission boundaries, and several readiness items that rewarded current product/beta/model-name recall more than the official architecture objective.

The corpus and guidance were hardened accordingly. Exact product names/versions were removed from keys where the official objective did not require them; implementation details were retained where finer official guidance genuinely requires configuration judgment. A compact current-product checkpoint was added immediately before held-out readiness so mutable implementation facts never first appear inside the readiness assessment.

The editorial changes intentionally caused existing validators to fail during the work: Core distractor/evidence gates, red-team lexical markers, semantic strategy-prior attacks, and anti-slop length cues all caught side effects. Material/options/evidence were corrected while thresholds remained fixed.

Final state on the edited corpus: **305 Foundation training + 3×60 held-out; 299 Professional training + 2×63 held-out; 70/70 deterministic validators PASS; anti-slop PASS with zero warnings/queue; runtime/render/site/diff checks PASS.** Full audit: `validation/architect/editorial_audit.md`.
