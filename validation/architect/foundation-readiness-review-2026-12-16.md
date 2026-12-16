# CCAR-F readiness review — 2026-12-16

Scope: Foundations only; Professional deferred. No source question changes, no commit/push. Existing worktree was dirty and main ahead of origin by 4, HEAD 39fd592. Validators regenerate reports.

## Official baseline
- Current guide v1.1 November 2026: https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf
- Document control says registration, identification and support updates only. 60 MC/MR items, 120 min, 4 of 6 scenarios, scaled pass 720. Weights 27/18/20/20/15, unchanged from repository July snapshot. Update official metadata and registration information without broadening scored scope. Do not equate scaled 720 with 72% raw.

## Candidate calibration (not key authority)
- https://www.reddit.com/r/ClaudeCertified/comments/1y1t6it/passed_claude_certified_architect_foundations/ — Nov 21: experienced AI engineer used Matthew Purcell free mock and cheat sheet; actual exam somewhat harder.
- https://www.reddit.com/r/ClaudeCertified/comments/1xhcmry/exam_experience/ — Oct 28: enterprise architect, 8–10 hours over four days; dense scenarios, MCP, CLI tools, instruction hierarchy, prompt/context and subagent coordination.
- https://certsafari.com/exam-experiences/anthropic/claude-certified-architect-foundations?validated=false — November/December self-reports, some credential-verified: long or underspecified scenarios, close distractors, MCP, structured output, context, CI/headless, optimization. Failed reports include 708 and 608 (latter after ~80% practice), so familiar-bank score is insufficient. Report at 921 noted comparison of two prompts as a missing training format. Treat only as general format feedback; do not reconstruct confidential exam content.
- https://note.com/_chasoso/n/n9e88a05d14fa?hl=en — November four-certification comparison: Foundations personally hardest, practical CLI knowledge and Claude-specific judgment.
- https://certmadeeasy.com/claude-certification/how-hard — Dec 13 practice-provider analysis (301 learners, 63,569 responses across certifications, Aug 16–Dec 6); CCAR-F first-try domain accuracy 51% Claude Code, 55% MCP, 56% prompting, 56% context, 57% architecture. Not live exam data. Signals: overengineering, structural vs prompt fixes, wrong configuration scope.

## Fresh local regression
Rivet processes 4752–4760. Seven ten-lens suites: 61/70 PASS, 9 FAIL; anti-slop FAIL separately. Foundation-specific failures: 06 length cue (28.5% unique-longest; all held-out forms exceed 27% ceiling), 29.5% weak final pairs, 07 held-out A causal distractor rationale 68.9%, 12 surface-only attacker 38.6% vs 25% chance, 13 twelve lexical markers vs ceiling three, 19 evidence 42 days old, 21 global strategy prior attack 37.1% vs 25%, 40 option position reference f2-048. Anti-slop repeated opening, 13 Foundation queued items. Core objective/format coverage passed against old snapshot. Professional-only defects 47 and 60 deferred. Foundation manual audit handoff claims 485 active items audited as of Nov 6; new full item-by-item revalidation not performed today. No independent human validation or exam outcome data for this repository.

## Foundation-only priorities
P0: refresh official guide baseline and source-sensitive question evidence with real first-party checks; fix f2-048; harden plausible competing distractors and causal rationales without weakening validators; rerun all gates and verify generated artifact parity. P1: original practice on long scenarios with close options and alternate constraints; targeted configuration scope, CLI tool selection, parallel independent calls, prompt vs structural corrections, schema semantics, context handoff, CI/headless. Practice comparison of two supplied examples using independently authored scenarios. Preserve held-out isolation. P2: external unfamiliar mock, not memorized; timed English-only held-out forms with self-explanation after completion. Proposed local readiness threshold >=85% twice on unseen forms, >=75% each domain, finish with 15–20 min buffer; heuristic, not official scoring or pass guarantee.

## Learner route
Start with Foundation diagnostic (30–40 questions), review only missed/low-confidence objectives and use current-product checkpoint. Then 60-question fresh timed form; review errors; second distinct form before booking. Avoid all-bank linear reading. External cross-check: Matthew Purcell's mock if independently available, or other original practice bank. Keep Professional changes out of this iteration.
