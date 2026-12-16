# Editorial audit — Architect Foundation + Professional

Date: 2026-11-04

## Purpose

This audit answers a stricter question than the deterministic validator batteries:

> Can a learner use this repository as a serious, efficient preparation route, or can the bank still look internally consistent while teaching stale product behavior, hiding new facts inside readiness forms, or rewarding product-changelog recall instead of architecture judgment?

The official July 2026 exam guides remain the scope source of truth. Current first-party Claude documentation is used only to resolve mutable implementation behavior. Current product behavior does not expand the blueprint by itself.

## Method

The audit used five independent editorial checks on top of the existing 70 deterministic gates.

1. **Blind key review.** A deterministic stratified sample of 24 questions (training + held-out, across every Foundation and Professional domain) was answered before reading stored keys or rationales.
2. **Held-out teach-before-test review.** All 306 held-out items (180 Foundation, 126 Professional) were scanned against ordinary training and guidance to find cases where readiness introduced a mechanism that the learner had not previously been taught.
3. **Current-product review.** Suspicious commands, fields, lifecycle behavior, model/product names, version claims, and operational limits were checked against the exact first-party product surface rather than generic Claude documentation.
4. **Blueprint relevance review.** Product facts that are current but not justified by the official task statement/finer guidance were rewritten toward the durable architecture decision instead of being retained as changelog memorization.
5. **Regression review.** Every editorial change is required to pass the original validator batteries again. Thresholds are not relaxed to accommodate editorial changes.

The lexical novelty scan is intentionally not a release gate: it over-flags scenario-specific identifiers and ordinary hyphenated phrases. It is used only to generate a manual review queue.

## Blind sample result

The 24-item blind sample matched the stored answer keys **24/24**.

This is evidence that the sampled keys are independently defensible and that the questions generally expose a one-best-answer decision. It is not psychometric validation and it is not equivalent to an external human panel or a real-candidate cohort.

## False alarms rejected after exact-surface review

Two initially suspicious claims were retained after checking the correct product surface:

- **Foundation `f1-096`:** normal Claude Code natural-language naming does not guarantee a subagent invocation, but the Agent SDK documentation explicitly supports named subagent invocation as a deterministic delegation mechanism. The item is specifically an Agent SDK scenario.
- **Professional `p3-014` / `p4-060`:** generic OpenTelemetry resource attributes are resource-scoped, but the Agent SDK can supply environment values per `query()` invocation. The documented Agent SDK observability pattern supports per-user/team resource attributes through the query environment, so the original architecture is valid in that surface.

These cases are why the audit distinguishes product surfaces instead of applying one generic rule across Claude Code, Agent SDK, and Claude Platform.

## Real defects found

The editorial pass found defects that the previous 70/70 deterministic result did not expose.

### 1. Stale loaded-memory diagnostic

`f3-062` treated `/memory` as proof of which instruction files were loaded. Current Claude Code troubleshooting uses `/context all` and its **Memory files** section for loaded-state diagnosis; `/memory` is primarily the memory browse/edit interface.

Fix:
- rewrote `f3-062`;
- added ordinary training item `f3-097`;
- added the diagnostic rule to Foundation objective guidance.

### 2. Stale session-fork CLI semantics

`f1-076` encoded an older interpretation of `/fork`. Current interactive Claude Code distinguishes conversation branching from background-session forking.

Fix:
- removed CLI-command recall from the key;
- rewrote the item around the official session-state objective: fork a persisted Agent SDK session into a new identity while leaving the source unchanged;
- moved current CLI detail to the compact pre-readiness product checkpoint.

### 3. Workflow-specific resume behavior presented too generally

`f5-026` implied that completed agent work is generically reused on resume. That behavior is product/workflow-specific and was too broad for the official large-codebase context-management objective.

Fix:
- rewrote the item around durable state: reuse completed valid evidence, rerun unfinished/invalidated work, and revalidate only when inputs changed.

### 4. Bash permission wildcard wording was imprecise

`f3-040` described matching as generic prefix behavior.

Fix:
- aligned the explanation with current permission syntax: no wildcard means an exact command; `*` matches arbitrary text, and spacing controls the boundary.

### 5. Readiness introduced concurrency-safe scratchpad ownership before training taught it

The held-out item `f5-038` expected one scratchpad/namespace per concurrent writer, while ordinary training mainly taught scratchpads as durable memory.

Fix:
- added `f5-096`;
- added per-worker scratchpad ownership and coordinator merge to guidance.

### 6. Readiness introduced the permissions-vs-sandbox boundary before ordinary training taught it

Professional `p7-027` expects the learner to distinguish:
- built-in file tools → permission rules;
- Bash and child processes → OS-enforced sandbox.

Fix:
- added `p7-032`;
- added the boundary to Professional guidance.

### 7. Professional Usage API freshness was stale

`p4-043` conflated **1-minute bucket granularity** with **near-real-time freshness**. The current recommended Usage and Cost Analytics API can expose 1m buckets while the data itself refreshes on a much slower ingestion cadence.

Fix:
- rewrote the item so live incident detection uses application/API telemetry or OpenTelemetry;
- organization usage analytics is used for aggregate usage/cost reconciliation and historical analysis;
- updated Professional guidance and the current-product checkpoint.

### 8. Objective alignment defect in model selection

`p2-034` was assigned to model-selection objective 2.1 but tested unrelated platform-feature recall.

Fix:
- replaced it with a model-routing decision: routine low-risk slice on a faster/cheaper model only above a measured quality floor; stronger model for ambiguous/high-impact cases; slice-level validation of quality, latency, and cost.

## Product-trivia reductions

The audit also removed several cases where a current product name, beta identifier, exact function name, model name, or historical version was doing work that the official objective did not require.

Examples:

- `f1-060`: product label **Agent teams** → peer/team orchestration topology with direct inter-agent communication.
- `f1-051`: exact hook-name recall → required-branch completion/result accounting.
- `f1-065`: exact `listSessions()/getSessionMessages()` recall → persisted-session metadata/history APIs; names remain explanatory examples.
- `f3-008`: exact `AskUserQuestion` recall → focused pre-implementation elicitation and refinement.
- `p1-049`: hosted-product label → provider-operated managed runtime boundary.
- `p2-029`: dated context-edit identifier → content class, pressure trigger, recent-state retention, and exemption policy.
- `p3-035`: beta tool-search identifier → natural-language/BM25 discovery versus regex search.
- `p3-051`: exact HTTP-error recall → non-deferred bootstrap invariant for progressive discovery.
- `p3-072`: block-name trivia → preserve searchable catalog, normal tool-result flow, and discovery provenance across turns.
- `p3-085`: exact Voyage model name → multimodal indexing strategy.
- `p4-001`: telemetry environment-variable trivia → structural telemetry versus sensitive payload content.
- `p4-005`: beta span-name trivia → causal trace structure across model, permission, tool, and subagent layers.
- `p5-055`: exact MCP metadata spelling → mandatory tool-specific human approval that broad allow cannot bypass.
- `p7-029`: old CLI-version behavior → current hook-debug semantics: event, exact tool-name matcher, argument-level `if`.

Implementation-specific facts are retained when the official finer guidance actually requires implementation/configuration judgment, such as MCP environment expansion, CI capability restriction, hook behavior, permission matching, and session mechanics.

## Teach-before-test route

The training route now contains a compact **current-product checkpoint** before held-out readiness.

Its purpose is deliberately narrow:
- keep mutable product facts out of the main architecture learning path;
- expose the small set of current operational details that remain relevant to scored scenarios;
- prevent readiness from becoming the first place the learner sees those facts.

The checkpoint explicitly states that the official exam guide defines scope and that current docs resolve implementation behavior rather than expanding the exam.

## Evidence registry discipline

The strict `question_evidence.json` registry remains limited to the scored claims that the deterministic volatility detector requires. The editorial audit keeps additional manually checked product facts here instead of weakening the registry's no-extra-entry invariant.

The existing evidence matrix was re-reviewed on 2026-11-04 and kept on one review date so stale mappings fail deterministically.

## What the audit proves — and what it does not

The audit materially strengthens the case that the repository is **not a random AI-generated question bank**:

- sampled keys were independently answerable without seeing stored answers;
- held-out material was reviewed for teach-before-test violations;
- real stale product behavior was found and corrected;
- exact product/version trivia was removed where it did not serve the official objective;
- product-sensitive implementation details were checked against current first-party surfaces;
- regression gates were kept fixed and were allowed to fail after editorial edits.

It still does **not** prove real-exam pass probability. The missing external evidence is empirical:
- independent human reviewers;
- real learners studying only from this route;
- post-exam calibration against actual candidate outcomes.

The next meaningful validator is therefore not an eighth static heuristic battery. It is learner/outcome calibration.

## Release verdict

**Status: FIT FOR SERIOUS EXAM PREPARATION, with an explicit non-psychometric caveat.**

On the exact corpus after this editorial pass:

- Foundation ordinary training: **305** items; held-out readiness remains **3 × 60**.
- Professional ordinary training: **299** items; held-out readiness remains **2 × 63**.
- Blind stratified editorial sample: **24/24** agreement with stored keys before the keys/rationales were inspected.
- All held-out items reviewed through teach-before-test/support scans, with product-fact novelty used as a manual review queue rather than an automatic truth metric.
- Core, Judgment, Red-team, Semantic stress, Transfer stress, Robustness stress, and Learnability stress: **70/70 PASS**.
- Anti-slop: **PASS with zero warnings and zero queued items**.
- Exam engine, render tests, JavaScript syntax checks, static-site build, and `git diff --check`: **PASS**.

The editorial pass materially changed the recommendation. Before this audit, the repository had green internal gates but still contained stale product behavior, a model-selection objective mismatch, and cases where held-out readiness could introduce product facts before the learner had been taught them. Those defects were found because the audit did not trust the validators.

After the fixes and clean regression, the repository is suitable as the primary preparation route for Foundation and then Professional. The intended efficient path is diagnostic targeting rather than exhaustive linear consumption of every question.

This is still **not a guarantee of passing the live exams**. The remaining uncertainty cannot be removed by adding more deterministic validators. It requires external evidence: independent reviewers and, most importantly, real learners who prepare with this route and report actual exam outcomes.
