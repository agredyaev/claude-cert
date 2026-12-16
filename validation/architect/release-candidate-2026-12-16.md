# Architect release candidate — 2026-12-16

Status: **LOCAL CANDIDATE / NOT RELEASED**. No validation thresholds were relaxed.

## Scope and build

- Foundation: 485 scored items, 305 training, three 60-item held-out forms; all Foundation validation findings clear in the final run.
- Professional: 425 scored items, 299 training, two 63-item held-out forms. Official blueprint/format, evidence coverage, rationale, transfer and learnability checks pass.
- Additional Foundation scenario exam: 90 original items, 15 different four-case combinations. Scenario navigation, exact MC/MR grading, persisted attempt and deadline tested.
- Reviewed 27 Professional product-sensitive question evidence mappings against current first-party documentation; total detector-sensitive evidence coverage 49/49 in the final core PASS.
- Editorial rewrites improve scenario-specific hinges and make wrong alternatives more technically comparable. Selected readiness items were editorially revised without changing their answer letters. The Foundation manifest restores two previously committed assessment members displaced by new training items; Professional membership is restored to the pre-build manifest. The ordinary generator now pins IDs and re-computes descriptive metadata instead of silently resampling. Two complete consecutive builds confirmed unchanged membership; four dedicated unit tests passed.

## Final local validation

Rivet (uv) capture 5131–5142. 67/70 validation lenses passed; anti-slop and all functional suites passed (engine, render, scenario, manifest).

| Battery | Pass |
|---|---:|
| Core | 9/10 |
| Judgment | 10/10 |
| Red team | 9/10 |
| Semantic stress | 9/10 |
| Transfer | 10/10 |
| Robustness | 10/10 |
| Learnability | 10/10 |

Remaining blockers, all Professional:
- 06: readiness B correct option has highest stem overlap in 39.1%, ceiling 39%.
- 12: surface-only attacker accuracy 41.1% against 25% chance, ceiling 35%.
- 21: same-objective strategy-only attacker accuracy 37.1% on 70 informative held-out single-answer items against 25% chance, ceiling 35%.

Do not publish while any required gate fails. Do not adjust thresholds or shuffle away informative held-out questions to manufacture a green result. Additional independent editorial review and real learner calibration are needed; statistical tests are not evidence of equivalence to the live certification exam.

## Local learner path

```bash
cd /Users/fingerbib/project/claude-cert
uv run --no-project node scripts/serve-docs.mjs 8099
```

Open http://localhost:8099/claude-cert/ and use Foundation diagnostic -> targeted material -> scenario exam -> review -> untouched readiness form. The local scenario simulator is at `practical/scenario-en.html` under the site base. The public GitHub Pages site is not updated by this candidate.
