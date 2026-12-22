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
