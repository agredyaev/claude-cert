# Foundation editorial closeout — 2026-12-17

**Foundation semantic review: PASS.** This is a local release candidate, not an actual-exam calibration or a deployed build. All runs used Rivet and `uv run --no-project`. No validation threshold was relaxed. The earlier [strict checkpoint](strict-validation-2026-12-17.md) remains historical.

## Independent blind and editorial passes

The blind packets withheld keys, IDs, objective labels and explanations, and randomized answer positions. Reviewers saved their answer sets and reasons before opening separate editorial packets. The follow-ups rotated reviewer assignments, re-randomized options and checked only changed items. Reviewers were AI sessions, not independent human subject-matter experts; the order of disclosure is self-attested. The source snapshots and item hashes are verified by the collector and the current semantic gate.

| Frozen bank | Evidence | Reviewed | Key agreement | Revision findings |
|---|---|---:|---:|---:|
| `3a5f52b` | [Full bank](foundation-semantic-review-2026-12-17.json) | 485 | 484 | 174 |
| `68fe6a9` | [First cross-review](foundation-semantic-recheck-2026-12-17.json) | 174 | 174 | 16 |
| `8909958` | [Second cross-review](foundation-semantic-final-2026-12-17.json) | 26 | 26 | 5 |
| `cd1481b` | [Closeout](foundation-semantic-closeout-2026-12-17.json) | 5 | 5 | 0 |
| Current exact item hashes | [Semantic gate](validate_foundation_semantic.py) | **485** | **485** | **0** |

690 item-level review events in total. The initial disagreement was a defensible competing interpretation of the MCP permission item (`f2-059`); the stem now distinguishes separate tool-level grants. No answer key, option letter, select count, item identity, or pinned readiness membership has changed. There were 176 distinct edited items compared with the checkpoint, including 74 changed stems/questions, 60 changed option sets, and 158 changed rationale sets (overlapping counts). Training objectives `f1-050` and `f3-079` now map to 1.7 and 3.3 respectively. `f1-019` was recast around scoped independent subagent handoffs rather than repeating session forking, retaining its original objective 1.3.

## Final checks

| Check | Result |
|---|---|
| Per-item structural, mapping and traceability ledger | 485/485; 22/22 flagged product-sensitive mappings with existing evidence |
| Foundation current semantic ledger | 485/485; no missing, stale or open records |
| Blueprint-aligned coverage | All 30 objectives; 305 training, 180 held-out; 459 MC + 26 MR |
| Pinned readiness forms | A/B/C each 60 questions, 3 MR; membership unchanged; objective-mix maximum JS 0.144 and total variation 0.3833 |
| Seven ten-lens validation suites | 67/70 PASS, only the three existing legacy Professional failures listed below |
| Professional December Form A | 18/18 PASS; 70 blind-reviewed items (60 scored, 10 pilot); not an untouched calibration form |
| Python manifest and validator unit tests | 4/4 and 5/5 PASS |
| Node exam, rendering, scenario, diagnostic and mock tests | PASS |
| Build and consistency | 43 pages minified; 4 Foundation + 3 Professional bank payload hashes and generated-site copies match; embedded scenario and Form A data match sources |

The five final fixes addressed actual boundaries in forced tool choice, interactive versus noninteractive hook deferral, rule-file location, stateless tool-message ordering, and the explicit context-budget requirement for phased implementation. Relevant first-party references: [parallel tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use), [tool result handling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls), [hooks](https://code.claude.com/docs/en/hooks), [path-scoped rules](https://code.claude.com/docs/en/memory#path-specific-rules). The source mappings and evidence in the earlier [key review](foundation-key-scope-review-2026-12-17.md) remain available.

## Guessability and remaining limitations

| Foundation heuristic | Before | Current |
|---|---:|---:|
| Training correct uniquely longest | 22.9% | 22.2% |
| Training correct uniquely shortest | 18.4% | 20.1% |
| Training stem-overlap | 31.2% | 33.3% |
| Held-out surface-only key attack, 171 singles | 33.3% | 34.5% |
| Global strategy-prior key attack | 34.1% | 32.6% |
| Same-objective strategy-prior key attack | 29.9% | 31.0% |

These are measured proxies, not evidence that guessability uniformly improved. The surface-only classifier is still appreciably above the 25% chance baseline and two of the cue metrics worsened. Foundation meets the existing gates, including the fixed-length cue ceilings after correction. The bank was edited with knowledge of its diagnostics, so the pinned forms are study-isolated but not untouched test data from the perspective of course developers. Do not optimize the same holdouts further or present them as calibrated predictors of certification success.

The [scenario simulator v4](scenario-content-audit.json) contains 90 original items in six cases, 15 four-case combinations and consistent domain draws. 37 short feedback explanations were expanded; the diagnostic count of explanations below ten normalized tokens is now zero. Its longest-answer proxy is 24.0%, but grouped options-only prediction remains 42.5%, core-trained options-only 35.6%, and grouped surface 39.1%. Use it as scenario practice, not sole readiness evidence. It is not included in the 485-item independent blind-review claim.

The legacy Professional failures remain unchanged: 06 form B stem overlap 39.1% (limit 39%); 12 surface-only 41.1% (chance 25%); 21 same-objective strategy prior 37.1% (70 informative singles, chance 25%). The independent untouched Professional Form B has not been produced. No push or live GitHub Pages verification. The content is original practice aligned to public official scope; no actual undisclosed exam questions or score-distribution data were used.

## Reproduce

```sh
uv run --no-project python validation/architect/validate_foundation_semantic.py
uv run --no-project python validation/architect/audit_foundation_per_item.py
uv run --no-project python validation/architect/validate_course.py
uv run --no-project python validation/architect/validate_redteam.py
uv run --no-project python validation/architect/validate_stress.py
uv run --no-project python validation/architect/validate_robustness.py
uv run --no-project python validation/architect/validate_transfer.py
uv run --no-project python validation/architect/validate_learnability.py
uv run --no-project python validation/architect/judgment/validate_judgment.py
uv run --no-project python validation/architect/validate_professional_mock_a.py
uv run --no-project python validation/architect/audit_scenario_content.py
```

The semantic gate reconstructs frozen packets from the Git history and requires the complete validated receipt chain; keep source commits in history. A changed item must be independently re-reviewed before the gate will pass again. Full final regression processes 5528–5548; semantic gate 5550; build/payload and 70-gate aggregation 5555.
