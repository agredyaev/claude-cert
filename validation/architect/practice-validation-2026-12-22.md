# Architect practice validation · 2026-12-22

Start with the [20-question Foundation diagnostic](https://agredyaev.github.io/claude-cert/practical/ru.html?mode=exam&length=quick). Use the [dashboard](https://agredyaev.github.io/claude-cert/ru.html) to review weak topics. English question wording is shared by the two interfaces. Use the four-case simulation after practicing and save the three reserved forms for readiness checks.

## Scope of this run

The exact current hashes of 485 Foundation items match the [December 17 review chain](foundation-editorial-final-2026-12-17.md). All 485 have matching blind choices and no open findings. The chain consists of AI review receipts. This run verified those receipts and reread the stems and keys of the 22 product-sensitive Foundation items. It did not repeat the entire blind panel. The local release check verified the full chain before submission. The existing remote workflow is unchanged. See [hooks](https://code.claude.com/docs/en/hooks), [MCP configuration](https://code.claude.com/docs/en/mcp), [CLI reference](https://code.claude.com/docs/en/cli-reference), [memory](https://code.claude.com/docs/en/memory), [tool choice](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) and [batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing).

The Russian dashboard, learning sequence, decision prompts and feedback received an editorial pass. The Foundation questions and scoring stayed unchanged. The three reserved forms each retain their original 60 IDs and three multiple-response items. Training contains 305 other questions.

## Professional practice

Sixteen legacy Professional items received editorial changes after a review of the diagnostic reports. The changes distinguish local orchestration from the [Agent SDK subprocess](https://code.claude.com/docs/en/agent-sdk/hosting), require a concrete audio latency objective, separate lexical overlap from factual correctness, clarify the [sandbox configuration](https://code.claude.com/docs/en/sandbox-setup), and remove an implied overnight batch guarantee. Other sources include [agent teams](https://code.claude.com/docs/en/agent-teams), [inference geography](https://platform.claude.com/docs/en/manage-claude/data-residency), [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) and [effort](https://platform.claude.com/docs/en/build-with-claude/effort). Neither stored keys nor form membership changed. These are editorial corrections to known test forms. Their results describe regression performance and cannot establish generalization to unseen material.

| Regression check | Previous | Current |
|---|---:|---:|
| [Professional legacy form B, stem overlap](reports/06-distractor-quality.json) | 39.1% | 28.3% |
| [Professional surface-only prediction](redteam-reports/12-blind-surface-key-attack.json) | 41.1% | 28.4% |
| [Professional same-objective strategy prediction](stress-reports/21-strategy-prior-key-attack.json) | 37.1% | 28.8% |
| Foundation surface-only prediction | 34.5% | 34.5% |

All seven ten-check suites passed with unchanged thresholds. The 30% aspirational target remains open for Foundation. Foundation options-only accuracy is 38.6% and [scenario grouped options-only accuracy](scenario-content-audit.json) is 42.5%, compared with 25% chance on single-answer questions. Practice scores do not estimate a certification pass probability.

The [December Professional mock A](dec2026-mock-a-audit.json) passed 18/18 checks. It remains a development form. The 63-question legacy B is distinct from the pending independent 70-question December B. The December diagnostic is for locating learning gaps.

## Build checks

The training engine, rendered screens, scenario simulator, December diagnostic, timed mock, readiness manifest and mock validator tests passed. All seven payloads matched the generated site and their content-derived filenames. The scenario and December mock A JSON embedded in HTML matched the source data. The build minified 43 pages. The proposed extended CI file is preserved at commit 99e9802. The existing Pages workflow runs its original subset of the checks. Run the full review locally with a complete Git history. This report describes the local build before deployment.

## Study material review · 22 December 2026

[Foundations v1.1](https://agredyaev.github.io/claude-cert/guides/ru.html#two-focused-study-sessions) and [Professional v1.1](https://agredyaev.github.io/claude-cert/guides/professional-ru.html#december-2026-study-route) now distinguish exam terminology from runtime constraints. The sources of scope are the [November Foundations guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf) and [7 December Professional guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf). English content is shared by the English and Russian interfaces.

| Scope | Worked decisions | Practice available before timed assessment | Separate assessment |
|---|---:|---|---|
| Foundations | 30/30 | 305 items, 8–14 per task, plus six short cases and four labs | Three disjoint 60-item forms |
| Current Professional | 39/39 | One diagnostic per skill and two timed cases with eight decisions | Form A has 70 items, with 1–2 scored items per skill |

Reproduce the coverage check with `uv run --no-project python validation/architect/validate_study_routes.py`. It checks alignment of identifiers, worked sections, December weights and practice membership. A tag or a prior review receipt cannot establish calibration or factual accuracy by itself. This pass included targeted checks of error-prone details in the guides and exercises. It did not independently re-adjudicate every answer. No fresh candidate outcome dataset is available to estimate a pass probability.

| Decision revised | Primary documentation |
|---|---|
| Cache lifetime, eligibility and cost | [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) |
| Client and server tool continuations, truncation | [Stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) |
| Normalization and enforcement | [Hooks](https://code.claude.com/docs/en/hooks), [permissions](https://code.claude.com/docs/en/permissions) |
| Matching reads and edits, skill pre-approval, private MCP scope | [Memory](https://code.claude.com/docs/en/memory), [Skills](https://code.claude.com/docs/en/skills), [MCP](https://code.claude.com/docs/en/mcp) |
| Expiration and partial results | [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing) |
| Runtime ownership and branching | [Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview), [sessions](https://platform.claude.com/docs/en/agent-sdk/sessions) |

A [post-7 December Foundations account](https://www.reddit.com/r/ClaudeCertified/comments/1yn3jza/i_did_both_ccarf_and_ccdvf_post_dec_7_the/) informed the short decision exercises. A [9 December Professional attempt](https://sal-blog.com/claude-certified-architect-professional-fail/) and [discussion of the updated Professional exam](https://www.reddit.com/r/ClaudeCertified/comments/1yhh551/ccarp_december_7_onwards_feedback/) informed timed reading and comparing alternatives under competing constraints. The accounts are self-reported. No frequency estimates or exam items are inferred from them. Reports from the earlier Professional version were excluded from current timing guidance.

## Optional recall exercise

On the 39 single-answer December diagnostic items the existing surface classifier reached 62.18% with question text and 41.67% using options alone (25% random baseline). This is a material limitation. [Recall mode](https://agredyaev.github.io/claude-cert/practical/professional-dec2026.html?recall=1) hides the options until a learner records an initial decision. It is the same diagnostic with a separate browser state. Only the selected answer is graded. Learners must compare their initial reason with the feedback. Every question links back to a worked decision. No item or model threshold changed in this step. Do not count repeat scores as independent evidence of mastery.

The 43-page build passed 1,612 internal reference checks. All 39 generated targets were present. The browser-state regression test covers the note requirement, reload, choice locking, feedback, navigation and separation from standard practice. Run it with `uv run --no-project node utils/test_professional_dec2026.mjs`.
