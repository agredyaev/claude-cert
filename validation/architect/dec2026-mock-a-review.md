# December 2026 Professional Form A — strict validation record (2026-12-17)

## Scope and evidence

The authoritative [December 7 Professional guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf), sections 4–7, defines 70 items, 60 scored plus 10 unscored, 120 minutes, and seven approximate **scored-item** domain weights (18/13/21/17/16/7/8). Form A uses different original scenarios from the 39-skill diagnostic and covers all 39 skills in its scored subset. Its 60/10 split is a practice design, not an official scoring model. The nine multiple-response items are a practice choice; the guide does not establish an exact MR mix. No confidential exam content or third-party questions were used.

| Domain | Official % | Scored | Unscored practice | Total |
|---|---:|---:|---:|---:|
| 1 | 18 | 11 | 2 | 13 |
| 2 | 13 | 8 | 1 | 9 |
| 3 | 21 | 13 | 2 | 15 |
| 4 | 17 | 10 | 2 | 12 |
| 5 | 16 | 9 | 2 | 11 |
| 6 | 7 | 4 | 1 | 5 |
| 7 | 8 | 5 | 0 | 5 |
| Total | 100 | 60 | 10 | 70 |

Allocation of scored items uses largest-remainder rounding with the D3/D5 equal-remainder tie resolved in domain order; pilot distribution is a local design. Each item has a skill tag, a contextual scenario, required response count, a source link, and option-specific rationale. Primary documentation consulted for product behaviors includes [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [tool-context management](https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context), [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs), [API errors](https://platform.claude.com/docs/en/api/errors), [evaluation](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests), [indirect injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks), [contextual retrieval](https://www.anthropic.com/research/contextual-retrieval), [MCP authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization), [hooks](https://code.claude.com/docs/en/hooks), and [plugins](https://code.claude.com/docs/en/plugins/overview). Source mapping and author rationale review do not replace independent expert validation.

## Gate results

Run `uv run --no-project python validation/architect/validate_professional_mock_a.py` to regenerate the SHA-256-bound report in [dec2026-mock-a-audit.json](dec2026-mock-a-audit.json). In revision 3, 10/18 checks passed: blueprint, counts, scored-skill coverage, response keys, scenario/rationale minimum, source contract, five independently recomputed quantitative questions, all-pairs proximity, shortest-option cue and stem-overlap cue. 34,895 comparisons against legacy Professional, the diagnostic and the form itself found no near-copy above the existing severe or suspicious lexical thresholds. This is a lexical check, not proof of semantic independence.

| Cue attack | v1 | v3 | Maximum |
|---|---:|---:|---:|
| Legacy-trained surface, singles | 67.6% | 47.1% | 35% |
| Legacy-trained options-only, singles | 78.3% | 46.3% | 35% |
| Diagnostic-trained surface, singles | 75.8% | 50.4% | 35% |
| Diagnostic-trained options-only, singles | 76.6% | 53.7% | 35% |
| Longest option, singles | 58.9% | 41.4% | 35% |
| Shortest option, singles | 8.3% | 13.3% | 35% |
| Stem overlap, singles | 32.1% | 30.6% | 39% |
| Legacy-trained options-only, exact MR key | 33.3% | 22.2% | 20% |
| Diagnostic-trained options-only, exact MR key | 55.6% | 27.8% | 20% |

61 singles (25% random baseline), nine two-of-five MR items (10% random exact-key baseline). Ties are counted fractionally; fitting does not use Form A labels. The small MR sample is noisy. Because the form was revised after these diagnostics, **it is development material, no longer independent evidence for the measured attacks**. Report all metrics rather than claiming success from the improved metrics. A separate, untouched form is required to assess generalization after editorial changes. No thresholds were relaxed.

Previous 70-lens legacy validation rerun: 67/70 PASS; failures 06 (stem overlap), 12 (surface cue) and 21 (strategy prior). It does not validate the current 70-item form, nor certify the 485 Foundation questions as individually re-reviewed. Existing and new release gates remain blocked.

## Executable independent review protocol

A named reviewer who did not author the form or see the key should solve all 70 before opening source data or results.

1. Export a shuffled blind packet:
   `uv run --no-project python validation/architect/review_professional_mock_a.py --export /tmp/ccarp-review-packet.json`
2. Reviewer returns JSON containing `form_sha256`, `reviewer`, `independence_attestation` (exact: "I did not author the form or see its key before answering."), and `answers` keyed by question number as strings. Each answer has `selected` (array of choice letters), `reason` (at least 12 words of scenario-grounded reasoning, with primary documentation for product-specific claims), and `issue` ("none" or a description of ambiguity or factual error).
3. Validate with `uv run --no-project python validation/architect/review_professional_mock_a.py --check /path/to/receipt.json`. Store a genuine complete receipt at `validation/architect/dec2026-mock-a-independent-review.json` only after review. The strict gate rejects missing/stale receipts, key disagreements and reported issues; it cannot independently verify reviewer identity or the truth of a self-attestation.
4. Any substantive revision invalidates the digest. A new review is required. Do not have the author fill in the review receipt or use the known key to simulate an independent review.

## Engine and limitations

Local timed practice at `docs/practical/professional-dec2026-mock-a.html`. The timer continues through reload; exact multiple-response scoring; no keys, pilot label or rationales in the rendered question interface before submission; raw scored and pilot results separated after submission. Static GitHub Pages necessarily contains answer data client-side; this is not a secure proctored exam. User state is versioned by form revision. 150 randomized attempts, malformed saved state, exact MR grading, pilot exclusion, deadline and UI handler tests passed; the gate itself has four regression tests.

Status: **DRAFT, RELEASE BLOCKED**. Independent review receipt and untouched control form missing, anti-guessing gate failing; no exam difficulty calibration or readiness guarantee. Do not publish as a qualified practice release.
