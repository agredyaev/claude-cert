# Architect learning and judgment methodology

## Purpose

This workspace prepares for **CCAR-F → CCAR-P** by building decision skill, not by
maximizing exposure to question text. A training item is useful only when it makes
the learner identify the governing constraints, select the best action, explain the
choice, compare plausible alternatives, and transfer the rule to another case.

## Evidence basis

Question construction follows the general one-best-answer principles in the NBME
Item-Writing Guide:

- the lead-in should be closed and focused;
- the item should be answerable conceptually before reading the options;
- options should be homogeneous and judged on one decision axis;
- the key must be the best answer under the stated facts, not merely a true fact;
- distractors should be plausible enough to discriminate between levels of understanding;
- option wording must not leak the key through length, grammatical fit, absolutes, or
  lexical copying from the stem.

Learning flow uses evidence-supported practices summarized by APA, AERO, and IES:

- retrieval practice before restudy;
- explanatory, timely feedback;
- self-explanation before rationale reveal;
- spacing and interleaving;
- varied contexts to improve transfer;
- low-stakes diagnosis for choosing what to study;
- held-out readiness items so mastery is not measured only on familiar questions.

Sources reviewed:
- https://www.nbme.org/sites/default/files/2021-02/NBME_Item%20Writing%20Guide_R_6.pdf
- https://www.apa.org/ed/schools/cpse/cognition-learning.aspx
- https://www.edresearch.edu.au/guides-resources/practice-guides/spacing-and-retrieval-practice-guide-full-publication
- https://www.edresearch.edu.au/guides-resources/practice-guides/vary-practice
- https://ies.ed.gov/use-work/awards/developing-retrieval-monitoring-feedback-rmf-method-improving-durability-efficiency-student

These sources guide assessment and learning design. They do **not** override the
official Anthropic exam guides for certification scope.

## Judgment item model

A strong architecture item has six parts:

1. **Decision context** — enough system context to understand what is being decided.
2. **Governing factors** — usually 1–3 facts that should change the answer:
   reversibility, risk, latency, cost, uncertainty, scope, permissions, provenance,
   coordination overhead, lifecycle phase, or stakeholder requirement.
3. **Closed lead-in** — asks for the best decision, next action, diagnosis, or design.
4. **Homogeneous alternatives** — all options operate at the same decision layer.
5. **One defensible key** — the selected answer best satisfies the stated factors.
6. **Contrastive rationale** — explains the key and why each plausible alternative
   fails the scenario constraint.

A question is **recall-heavy** when knowing one product fact is sufficient and the
scenario adds no decision-relevant information. Recall items are allowed when the
official task statement explicitly requires configuration or behavior knowledge, but
they must not dominate the readiness signal.

## Decision-rule and trap layer

`validation/architect/decision_taxonomy.json` adds a cross-track reasoning layer on top
of the official objectives. It is deliberately marked as training methodology rather
than official exam scope. Every Foundation and Professional task inherits explicit
**decision rules** and **trap families**. A decision rule states what should govern the
choice and names the failure mode it prevents. A trap family identifies a plausible
wrong reasoning pattern, such as:

- generic best practice overriding an explicit constraint;
- eventual solution instead of the first required action;
- workaround instead of root cause;
- overengineering instead of the minimum sufficient change;
- guidance confused with enforcement;
- capability confused with authorization;
- local optimization that breaks an end-to-end requirement;
- a proxy metric substituted for the actual outcome;
- parallelism across a dependency;
- false precision when evidence is conflicting or incomplete;
- current product behavior silently substituted for the exam-guide snapshot.

The generated ontology links each official task to these rule/trap IDs. This makes it
possible to practice the same architectural judgment across different scenarios rather
than memorizing product nouns or recurring answer wording.

## Learning loop

Default loop:

1. Diagnostic retrieval.
2. Study only the material needed for the diagnosed gap.
3. Solve a new item.
4. Commit a short self-explanation before feedback.
5. Compare the explanation with all option rationales.
6. Solve a varied case on the same task statement.
7. Revisit misses after a delay.
8. Interleave similar concepts so the learner must discriminate between them.
9. Complete hands-on cases / capstone work.
10. Use held-out readiness forms for final calibration.

## Fast-preparation protocol

The default study sequence is optimized for transfer per minute, not for reading every
page in order. Use these steps:

1. **Constraint-first read.** Read the stem and identify the one or two facts that can
   change the decision: risk, reversibility, dependency, latency, cost, authorization,
   provenance, uncertainty, or stakeholder requirement.
2. **Pre-answer before choices.** State the likely decision rule in one sentence before
   reading the options. This prevents answer wording from teaching the rule implicitly.
3. **Discriminate, do not recognize.** For the final two plausible options, name the
   trap each rejected option commits. If you cannot explain the rejection, count the
   item as weak even when the selected letter is correct.
4. **Classify the miss.** Record whether the error was a knowledge gap, a decision-hinge
   miss, a distractor/trap error, or stale/current-product confusion. Restudy only the
   relevant layer.
5. **Interleave confusable pairs.** Practice workflow vs agentic, subagent vs direct
   execution, guidance vs enforcement, capability vs authorization, root cause vs
   workaround, and quality vs cost/latency trade-offs together rather than in isolated
   blocks.
6. **Space by confidence.** High-confidence misses return first; correct answers with
   weak reasoning return before confidently justified answers. Familiarity with the
   wording never counts as mastery.
7. **Transfer immediately.** After learning a rule, solve a different scenario that
   preserves the governing constraint but changes the domain nouns and surface story.
8. **Protect held-out forms.** Do not browse, explain, or memorize their items before a
   readiness attempt. They exist to estimate transfer, not study-set recall.

For Professional, add an architecture-production loop after item practice: problem
frame → ADR/trade-offs → integration/trust boundaries → evaluation gates → governance
→ cost/latency → observability → stakeholder explanation → handoff. This prevents a
high question-bank score from standing in for end-to-end architecture skill.

## Mastery policy

Foundation task-statement mastery requires repeated correct solutions to distinct
items; one correct response is not mastery. A later miss resets the current success
streak. Readiness additionally requires hands-on work and held-out evaluation.

Professional readiness additionally requires an end-to-end capstone that forces
architecture, integration, evaluation, governance, stakeholder, operational, and
handoff decisions to coexist in one system.

## Ten independent validation lenses

Each lens loads the corpus independently and does not consume another validator's
result.

1. Official scope and scenario alignment.
2. Cognitive demand: judgment vs recall.
3. Decision-hinge clarity and factor sufficiency.
4. One-best-answer / key defensibility.
5. Distractor plausibility and option homogeneity.
6. Cue resistance.
7. Contrastive rationale quality.
8. Transfer and case diversity.
9. Learning-loop quality.
10. Held-out readiness and calibration integrity.

Automated signals are review queues, not substitutes for expert review. Especially
for lenses 4 and 5, a stratified stress sample is manually adjudicated.
