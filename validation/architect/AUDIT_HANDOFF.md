# Architect source-of-truth audit handoff

Updated: 2026-11-06 Europe/Madrid

## Purpose

This file is the restart point for the manual source-of-truth audit of the Claude Certified Architect preparation repository.

Scope is **Architect Foundation + Architect Professional only**. DevOps is out of scope.

The goal is not merely to make validators pass. Learner-facing questions, answer keys, correct-answer explanations, distractor explanations, and architecture guidance must match current first-party Anthropic / Claude Code documentation. Product surfaces must not be mixed accidentally (Claude Code vs Agent SDK vs Messages API vs Managed/hosted features).

A green validator is a regression gate, not proof that the manual audit is complete.

## Active learner-facing banks

| File | Role | Size | Manual audit status |
|---|---|---:|---|
| `ccaf/data/imported_en.json` | Main Foundation bank | 475 | **CLOSED 475/475.** Complete manual source-of-truth thematic sweep across 1.1-5.6, including correct answers, distractor explanations, current-doc semantics, and validator 05 checkpoints. |
| `ccaf/data/multi_en.json` | Active Foundation multi-select bank | 10 | **CLOSED 10/10.** Independently source-checked after imported_en, including multi-select cardinality, distractors, current CLAUDE.md scoping, MCP error semantics, sessions, plan mode, and Structured Outputs. |
| `ccaf/data/mock_en.json` | Legacy/mock bank | 60 | **Excluded from the active 910-question bank.** Do not count as learner-facing source-of-truth coverage unless scope changes explicitly. |
| `ccap/data/questions.json` | Professional bank | 425 | **IN PROGRESS / targeted only.** Many high-risk clusters were corrected earlier (permissions, hooks, sessions, subagents, plan mode, enterprise governance, CI/security), but the 1.1-7.3 Professional bank has not yet had a complete thematic source-of-truth sweep. |

Active total: **485 Foundation + 425 Professional = 910 questions**.

## Supporting content/data files

These are part of the course/build system but are not substitutes for auditing the active question banks.

### Foundation

- `ccaf/data/objectives.json`
- `ccaf/data/objective_guidance.json`
- `ccaf/data/readiness_ids.json`
- `ccaf/data/blueprint.json`
- `ccaf/data/domains.json`
- `ccaf/data/objective_map.json`
- `ccaf/data/principle_map.json`
- `ccaf/data/scenario_cases.json`
- `ccaf/data/duplicates.json`
- `ccaf/data/domains_review.md`
- `ccaf/data/dedup_review.md`
- `ccaf/guide_en.md`

Status: these have been touched by broader course hardening/build work, but the current manual source-of-truth pass is centered on learner-facing question JSON. Revalidate/regenerate derived guidance after question-bank audit stabilizes.

### Professional

- `ccap/data/objectives.json`
- `ccap/data/objective_guidance.json`
- `ccap/data/readiness_ids.json`
- `ccap/data/capstone.json`
- `ccap/guide_en.md`

Status: supporting material exists and has prior validation coverage; it still needs final consistency checking against the fully audited Professional bank.

### Generated artifacts

- `ccaf/dist/**`
- `ccap/dist/**`
- `docs/**`

Status: generated/derived output. **Do not manually treat generated HTML/JSON as source of truth.** Rebuild only after source data is stable, then regression-check generated artifacts.

## Validation/source files

| File | Purpose | Current status |
|---|---|---|
| `validation/architect/validate_course.py` | Main architecture-course regression validator | Active. Do not weaken to make content pass. |
| `validation/architect/question_evidence.json` | First-party evidence map for detector-sensitive questions | **49 entries. Current required coverage 49/49.** |
| `validation/architect/reports/05-key-defensibility.json` | Machine-readable gate result | Current last known status: **PASS** |
| `validation/architect/reports/05-key-defensibility.md` | Human-readable gate report | Current last known status: **PASS** |
| `validation/architect/current_docs_review.md` | Current-doc snapshot / known volatile semantics | Active reference; update when current docs materially change. |
| `validation/architect/source_matrix.json` | Blueprint/source matrix | Active supporting source map. |
| `validation/architect/official_baseline.json` | Official baseline metadata | Supporting validation input. |
| `validation/architect/external_evidence.md` | External/community evidence | Supporting only; first-party docs win for product semantics. |
| `validation/architect/decision_taxonomy.json` | Decision taxonomy | Supporting methodology/coverage. |
| `validation/architect/knowledge_ontology.json` | Knowledge ontology | Supporting coverage/robustness. |
| `validation/architect/content_hardening.md` | Content-hardening notes | Supporting. |
| `validation/architect/editorial_audit.md` | Editorial audit notes | Supporting. |
| `validation/architect/validate_redteam.py` | Red-team validator | Must rerun after manual audit completion. |
| `validation/architect/validate_stress.py` | Stress validator | Must rerun after manual audit completion. |
| `validation/architect/validate_transfer.py` | Transfer validator | Must rerun after manual audit completion. |
| `validation/architect/validate_robustness.py` | Robustness validator | Must rerun after manual audit completion. |
| `validation/architect/validate_learnability.py` | Learnability validator | Must rerun after manual audit completion. |
| `validation/architect/lint_slop.py` | AI-slop/editorial lint | Rerun after content stabilizes. |
| `validation/architect/reports/**` | Standard validator reports | Generated; rerun after source changes. |
| `validation/architect/redteam-reports/**` | Red-team reports | Generated; rerun later. |
| `validation/architect/stress-reports/**` | Stress reports | Generated; rerun later. |
| `validation/architect/transfer-reports/**` | Transfer reports | Generated; rerun later. |
| `validation/architect/robustness-reports/**` | Robustness reports | Generated; rerun later. |
| `validation/architect/learnability-reports/**` | Learnability reports | Generated; rerun later. |
| `validation/architect/judgment/**` | Judgment-review methodology/reports | Supporting/manual-review layer; rerun/review after content stabilizes. |

## Current regression checkpoint

Run:

```bash
uv run python validation/architect/validate_course.py --only 5
```

Last known result after the most recent edits:

```text
PASS  05-key-defensibility: Answer-key integrity, current-document freshness, and limits on brittle implementation recall.
```

Current evidence coverage: **49/49** detector-sensitive questions.

Also verified at the checkpoint:

```bash
uv run python -c "import json; json.load(open('ccaf/data/imported_en.json')); json.load(open('validation/architect/question_evidence.json')); print('json ok')"
```

The active JSON parsed successfully.

## Manual audit coverage so far

Legend:

- **CLOSED** = current task block in `imported_en.json` had a manual source-of-truth pass over correct-answer claims plus a distractor/absolute-language pass, followed by validator 05.
- **NEAR-CLOSED** = material source check and fixes done, but one final local sweep remains.
- **TARGETED** = important individual questions/clusters corrected, but the whole task/domain has not been manually swept.
- **PENDING** = no complete manual sweep in this phase.

### Foundation `ccaf/data/imported_en.json`

| Task | Questions | Status | Main first-party sources used |
|---|---:|---|---|
| 1.1 | 15 | **CLOSED** | Messages tool loop/stop reasons, Agent SDK vs Client SDK current boundary, tool-result state management |
| 1.2 | 16 | **CLOSED** | Coordinator/subagent orchestration, current subagent failure/partial-output semantics, agent-team topology, explicit context handoff |
| 1.3 | 15 | **CLOSED** | Agent SDK subagents: invocation, fresh context, resume/fork, tool restrictions, nested delegation, per-agent model overrides |
| 1.4 | 16 | **CLOSED** | Agent SDK hooks/permissions: matcher semantics, PreToolUse enforcement, updatedInput, onFailure, decision priority, structured handoffs |
| 1.5 | 18 | **CLOSED** | Agent SDK hooks: input/output rewrites, async side effects, matcher behavior, decision priority, approval/failure boundaries |
| 1.6 | 16 | **CLOSED** | Building Effective Agents + multi-agent research: fixed chains, parallel fan-out/join, adaptive orchestrator-worker decomposition |
| 1.7 | 15 | **CLOSED** | Agent SDK/Claude Code sessions: resume/continue/fork, persistence, cross-directory/host state, CLI non-interactive continuation, max-turn recovery |
| 2.1 | 16 | **CLOSED** | Tool-definition guidance, tool selection, prompting examples |
| 2.2 | 15 | **CLOSED** | MCP tool errors/validation, current SDK behavior |
| 2.3 | 16 | **CLOSED** | `tool_choice`, parallel tool use, AgentDefinition.tools, capability boundaries |
| 2.4 | 15 | **CLOSED** | Claude Code MCP config/scopes/resources/auth/env expansion |
| 2.5 | 15 | **CLOSED** | Claude Code Tools reference: Read, Write, Edit, Bash, Grep, Glob behavior |
| 3.1 | 17 | **CLOSED** | memory/rules, `claudeMdExcludes`, imports, InstructionsLoaded |
| 3.2 | 16 | **CLOSED** | Skills, legacy commands, frontmatter, `allowed-tools`, `disallowed-tools`, `context: fork` |
| 3.3 | 16 | **CLOSED** | path-scoped rules, glob/symlink semantics, InstructionsLoaded |
| 3.4 | 16 | **CLOSED** | plan mode / permission-mode lifecycle |
| 3.5 | 16 | **CLOSED** | Claude Code best practices, prompting/examples, executable checks/interviews |
| 3.6 | 16 | **CLOSED** | CLI, CI, structured output, `--restricted`, `--bare`, session continuity, sandbox/network boundaries |
| 4.1 | 16 | **CLOSED** | Prompting best practices: explicit criteria, examples, XML structure, prompt chaining |
| 4.2 | 16 | **CLOSED** | Prompting best practices: relevant/diverse/structured few-shot examples; API 2026-10-21 migration where applicable |
| 4.3 | 16 | **CLOSED** | Structured Outputs, strict tool use, `tool_choice`, schema limits, thinking compatibility |
| 4.4 | 15 | **CLOSED** | Structured Outputs plus deterministic semantic validation, bounded retry/error-feedback patterns |
| 4.5 | 16 | **CLOSED** | Message Batches: async economics, limits, per-item identity/retry, unordered results, server-tool support |
| 4.6 | 15 | **CLOSED** | Agent SDK subagents, read-only tool boundaries, Managed Agents workflows, durable multi-agent verification architecture |
| 5.1 | 16 | **CLOSED** | Context editing/compaction, Message Threads, stateless Messages API, long-context/tool-result management |
| 5.2 | 16 | **CLOSED** | Prompting best practices plus scenario-grounded escalation/ambiguity boundaries; identity factors kept policy-defined |
| 5.3 | 16 | **CLOSED** | Multi-agent failure propagation: empty-vs-failed distinction, partial evidence, recovery metadata, Managed Agents failure handling |
| 5.4 | 17 | **CLOSED** | Context engineering: compaction, structured note-taking, external artifacts, focused subagent handoffs, resumable manifests |
| 5.5 | 16 | **CLOSED** | Human-review sampling, confidence calibration against labeled evals, slice-level thresholds, distribution shift monitoring |
| 5.6 | 15 | **CLOSED** | Claim-level provenance, source/date metadata, conflict/inference preservation, temporal attribution across synthesis |

Important: `ccaf/data/multi_en.json` adds 10 active multi-select questions across tasks 1.4, 1.6, 1.7, 2.1, 2.2, 3.1, 3.4, 4.3, 4.4, 5.3. They were audited independently and are **CLOSED 10/10**.

## Material Foundation corrections in the current manual pass

### Domain 2

- `f2-006`: **answer key changed A -> D**. Current Anthropic guidance favors consolidating related operations into fewer tools when one clear action parameter can distinguish them; the former universal “split generic tool into three tools” answer was stale/overbroad.
- `f2-009`: removed speculative “keyword-driven bias” explanation; system instruction steering is enough to explain the observed routing.
- `f2-041`, `f2-063`: moved format-sensitive guidance toward documented schema-valid `input_examples`.
- `f2-076`: made the reason for keeping profile/permissions tools separate an explicit privilege/exposure boundary so consolidation guidance does not make the question ambiguous.
- `f2-047`: fixed exact-one tool cardinality. `tool_choice: any` alone requires tool use but does not prevent multiple tool calls; exact one requires `disable_parallel_tool_use: true`.
- `f2-003`, `f2-008`, `f2-058`: removed unsupported universal claims such as “agents tend to misuse…” and grounded capability reduction in the observed scenario/eval.
- `f2-049`: stopped assuming a suitable Jira community/vendor server necessarily exists; now requires evaluation/review first.
- `f2-055`: clarified connected MCP servers vs deferred individual tool definitions.
- `f2-057`: clarified MCP resources are not automatically injected merely because exposed; they need to be referenced/read.
- `f2-053`: corrected high-level MCP SDK validation/error wording; current TypeScript/Python high-level SDK behavior is not a universal wire-level law for every SDK/server layer.
- Cross-domain cleanup triggered by the MCP pass: `f1-023` and `f1-053` no longer present an Anthropic/MCP built-in `retryable` flag or application-defined error taxonomy as a protocol contract.

### Domain 3

- `f3-014`: narrowed `claudeMdExcludes` to the documented CLAUDE.md / rules use case and added first-party evidence.
- `f3-088`: corrected path-rule trigger semantics: Read/Write/Edit and qualifying Bash reads, not only Read.
- `f3-043`: corrected stale claim that `arguments` is not a SKILL.md field; it is real, but it defines named positional substitutions rather than numeric validation/autocomplete hinting.
- `f3-090`: corrected `user-invocable:false`: prevents manual slash invocation/removes from menu while Claude may still invoke; it does not mean “background”.
- `f3-064`: teaches current `disallowed-tools` capability removal for Skills and distinguishes one-turn skill restriction from longer-lived agent/deny boundaries.
- `f3-032`: current recommendation is project Skill under `.claude/skills/`; legacy `.claude/commands/` remains supported.
- `f3-030`: corrected symlink + path-rule trigger explanations and removed “any file access” overclaim.
- `f3-075`: corrected leading-slash glob explanation; leading slash is meaningful but does not make a single `*` recursive.
- `f3-001`, `f3-039`: removed irrelevant Vitest/performance claims; grounded glob behavior in Claude Code rules docs.
- `f3-015`, `f3-024`: updated plan-mode lifecycle: source edits are blocked in normal plan mode until plan approval; plan mode is still not an OS sandbox, and shell actions follow their separate permission flow.
- `f3-004`, `f3-041`: restored meaningful learner-facing situations instead of empty `situation` fields.
- `f3-025`: moved example rationale to current prompt-engineering guidance.
- `f3-022`, `f3-042`: tied machine CI output to documented `claude -p --json-schema` behavior and fail-closed structured-output handling.
- `f3-033`: replaced vague “hermetic config” wording with current `--restricted` + `--bare` boundary and explicit injected settings/tools.
- `f3-026`: clarified `-p` as the documented print/non-interactive interface without claiming every runner must literally hang forever in exactly the same way.
- `f3-072`: separated tool inventory/permission controls from OS-level network sandboxing; no-egress for allowed Bash/child processes needs sandbox/network isolation, not only permission rules.
- `f3-095`: current bare `--disallowedTools Bash` semantics retained as the no-Bash capability control.

## Important targeted corrections from earlier sessions

These are **already corrected**, but their surrounding task blocks may still require a complete thematic sweep.

### Sessions / resume / fork

- `f1-016`: fork isolates conversation history, not filesystem.
- `f1-042`: durable application state can be preferable to copying a whole local session directory when only semantic state is needed.
- `f1-054`: resume by session ID selects conversation history; it is not filesystem isolation or tenant authorization.
- `f1-069`: local Claude Code / Agent SDK sessions need their transcript/state; Managed Agents differ server-side.
- `f1-090`: session ID alone is insufficient without the persisted local session/transcript.
- `f1-092`: repeated ordinary AgentDefinition invocation creates a new isolated subagent; continuation requires resuming the prior subagent.
- `f1-101`: normal non-fork subagents need relevant parent decisions passed explicitly through delegation/shared state.

### Hooks

- `f1-001`: `systemMessage` is user-facing hook output, not a system-prompt replacement/tool-result replacement.
- `f1-004`: Notification hooks are not tool-result interception; matcher semantics differ from tool hooks.
- `f1-011`: async hook configuration corrected; an async hook cannot retroactively affect an action after launch.
- `f1-027`: replaced incorrect Notification use with PostToolUse; PostToolUse is too late to prevent execution.
- `f1-028`: PostToolUse receives original `tool_input`; issue is timing, not missing input.
- `f1-030`: `updatedInput` can replace an untrusted model argument with an authoritative verified value; no mandatory `permissionDecision: allow` pairing.
- `f1-031`, `f1-066`: corrected restrictive-result ordering.
- `f1-040`: fail-closed callback behavior uses documented failure controls; callback failure does not automatically mean block.
- `f1-067`: removed false claim that hook `permissionDecision: allow` bypasses the whole permission system.
- `f1-078`: SessionStart can add Claude context, not only user display.
- `f1-084`: matching hooks can run in parallel; dependent transformations should not be modeled as an ordered chain of separate hooks.

### Permissions / plan mode

- `f1-057`: `allowedTools` is not a capability allowlist.
- `f3-015`: plan-mode semantics corrected again in the current pass; see above.
- `f3-024`: transition from approved plan to implementation corrected.
- `p3-029`: narrow `allowedTools` + `bypassPermissions` does not make a read-only boundary.
- `p3-041`: hooks/deny/ask precede the permission mode; bypass does not erase them.
- `p5-003`: `bypassPermissions` is not “approve absolutely everything”.
- `p5-011`: `acceptEdits` semantics clarified.
- `p5-054`: removed corrupted text and clarified plan mode vs actual write paths.
- `p7-006`: clarified manual/default + explicit Bash ask; bypass does not remove every prompt/control.
- `p7-007`: managed permission-rule semantics corrected.
- `p7-018`: plan mode can be used programmatically via Agent SDK.
- `p7-025`: governed file mutations need FileChanged semantics rather than assuming PostToolUse(Edit|Write) covers every change.
- `p7-027`: security boundary audit identified the need to distinguish built-in file write boundary, Bash/child-process filesystem/network sandboxing, denied domains/strict network policy, and unsandboxed escape controls. Recheck this question again during the Professional full sweep because it is security-critical and version-sensitive.

### Subagents

- `f1-006`: current tool name is Agent; Task can appear as older/compatibility terminology.
- `f1-080`: intermediate tool activity remains in subagent context; parent receives the returned result.
- `f4-065`: normal non-fork subagent gets its own prompt/startup/tool context, not the entire parent conversation; fork is a separate case.
- `p1-067`: PostToolUse can inspect/transform after execution but cannot prevent the already-executed call; it does not create a separate investigation context.

### Other previously corrected current-doc facts

- OpenTelemetry attribution semantics
- forced tool choice vs thinking/model support
- server-side compaction limitations
- ZDR retention
- HIPAA / structured-output eligibility wording
- data residency
- DPA scope
- Tool Search regex/BM25 claims
- Team/HIPAA details
- Messages API sampling-removal claims
- Batch wording: 24h expiration rather than invented SLA
- organization analytics endpoint
- Messages API stateless behavior vs beta Message Threads
- Task -> Agent naming evolution
- stop-reason state-machine semantics

## Professional bank status

`ccap/data/questions.json` has **425 active questions** across tasks 1.1-7.3.

Current state: **manual thematic audit in progress**.

Closed tasks:

| Task | Questions | Status | Main source areas |
|---|---:|---|---|
| 1.1 | 12 | **CLOSED** | Search-result citations/private RAG, Tool Search, MCP connector, Memory, compaction, prompt caching/batch, model-routing by eval evidence |
| 1.2 | 12 | **CLOSED** | End-to-end architecture, Files API, context editing, Structured Outputs, PostToolUse audit boundary, MCP, Managed Agents, calibrated feedback paths |
| 1.3 | 12 | **CLOSED** | Building Effective Agents patterns: workflows vs agents, routing, sectioning/voting, orchestrator-workers, evaluator-optimizer, autonomy guardrails |
| 1.4 | 11 | **CLOSED** | Agent SDK subagents, Claude Code Agent Teams, Managed Agents dynamic workflows, authorization boundaries, parallel orchestration |
| 1.5 | 12 | **CLOSED** | Decomposition, Tool Search regex/BM25 + deferred loading, programmatic tool calling, context editing/compaction, scoped subagent decomposition |
| 1.6 | 12 | **CLOSED** | Business-value pillars, eval-driven model/effort routing, Message Batches economics/limits, SLO/failover, prompt caching |
| 2.1 | 12 | **CLOSED** | Model selection by evals, efficiency/capability-first paths, effort tuning, model lifecycle, Models API capabilities, current batch economics |
| 2.2 | 10 | **CLOSED** | Prompt engineering prerequisites, roles/XML/templates, indirect prompt-injection defenses, guardrail classifiers, explicit refusal policy |

High-risk targeted areas already corrected/source-checked outside these closed tasks include:

- p1: PostToolUse timing, mutation surface, subagent/result boundaries
- p3: permissions, `allowedTools`, `bypassPermissions`, hooks/ask/deny ordering
- p4: OpenTelemetry attribution
- p5: permission modes, `acceptEdits`, plan mode, interactive-required tools
- p6: tool inventory vs permissions and subagent capability boundaries
- p7: CI/enterprise governance, managed hooks/rules, FileChanged, plan mode, security/sandbox boundaries

Do **not** mark a Professional task complete just because one or more questions in it have been corrected. A 1.1-7.3 thematic sweep is still required.

## First-party source set used / pinned for this audit

### Certification / blueprint

- https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification
- https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional
- https://anthropic-partners.skilljar.com/page/claude-certification-exam-prep-courses

### Claude Code

- CLI reference: https://code.claude.com/docs/en/cli-reference
- Skills: https://code.claude.com/docs/en/skills
- Memory / CLAUDE.md / rules: https://code.claude.com/docs/en/memory
- Runtime hooks: https://code.claude.com/docs/en/hooks
- Agent SDK hooks: https://code.claude.com/docs/en/agent-sdk/hooks
- Agent SDK permissions: https://code.claude.com/docs/en/agent-sdk/permissions
- Agent SDK sessions: https://code.claude.com/docs/en/agent-sdk/sessions
- Agent SDK overview / Client SDK comparison: https://code.claude.com/docs/en/agent-sdk/overview
- Agent SDK subagents: https://code.claude.com/docs/en/agent-sdk/subagents
- Claude Code custom subagents: https://code.claude.com/docs/en/sub-agents
- Claude Code agent teams (experimental): https://code.claude.com/docs/en/agent-teams
- Ultrareview (current product example only; research preview, not used as a durable scored key): https://code.claude.com/docs/en/ultrareview
- MCP in Claude Code: https://code.claude.com/docs/en/mcp
- Sandboxing: https://code.claude.com/docs/en/sandboxing
- GitHub Actions: https://code.claude.com/docs/en/github-actions
- Feature overview: https://code.claude.com/docs/en/features-overview
- Settings reference: https://code.claude.com/docs/en/settings-reference
- Tools reference: https://code.claude.com/docs/en/tools-reference
- Monitoring / OpenTelemetry: https://code.claude.com/docs/en/monitoring-usage
- Network / TLS: https://code.claude.com/docs/en/network-config

### Claude Platform / API

- Search results / private RAG citations: https://platform.claude.com/docs/en/build-with-claude/search-results
- Files API: https://platform.claude.com/docs/en/build-with-claude/files
- Memory tool: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- Managed Agents overview: https://platform.claude.com/docs/en/managed-agents/overview
- Managed Agents sessions: https://platform.claude.com/docs/en/managed-agents/sessions
- Prompting best practices: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Prompt engineering overview: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
- Tool use mechanics: https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works
- Web search tool / result-error semantics: https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool
- Tool definitions / `tool_choice`: https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools
- Tool Search: https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool
- Tool reference: https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference
- MCP connector: https://platform.claude.com/docs/en/agents-and-tools/mcp-connector
- Message Batches: https://platform.claude.com/docs/en/build-with-claude/batch-processing
- Server tools / batch agentic loop: https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools
- Managed Agents multiagent orchestration: https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration
- Managed Agents workflow runs: https://platform.claude.com/docs/en/managed-agents/workflow-runs
- Message Threads: https://platform.claude.com/docs/en/build-with-claude/message-threads
- Context editing: https://platform.claude.com/docs/en/build-with-claude/context-editing
- Context windows: https://platform.claude.com/docs/en/build-with-claude/context-windows
- Compaction: https://platform.claude.com/docs/en/build-with-claude/compaction
- Manage tool context: https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context
- Prompt caching: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Stop reasons: https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons
- Thinking: https://platform.claude.com/docs/en/build-with-claude/thinking
- API/data retention: https://platform.claude.com/docs/en/manage-claude/api-and-data-retention
- Model overview: https://platform.claude.com/docs/en/models/overview
- Model selection: https://platform.claude.com/docs/en/about-claude/models/choosing-a-model
- Pricing: https://platform.claude.com/docs/en/about-claude/pricing
- Evaluation success criteria: https://platform.claude.com/docs/en/test-and-evaluate/define-success

### MCP / Anthropic research

- MCP specification 2026-07-28: https://modelcontextprotocol.io/specification/2026-07-28
- MCP tool concepts: https://modelcontextprotocol.io/docs/concepts/tools
- Contextual Retrieval: https://www.anthropic.com/research/contextual-retrieval
- Building Effective Agents: https://www.anthropic.com/research/building-effective-agents
- Effective context engineering for AI agents: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Multi-agent research system engineering write-up: https://www.anthropic.com/engineering/multi-agent-research-system

First-party Anthropic/Claude docs are authoritative for product semantics. MCP specification is authoritative for protocol semantics. Community/exam-experience sources may inform coverage/difficulty, but must not override current official product behavior.

## Known source conflicts / volatility to preserve

From `validation/architect/current_docs_review.md`:

- Tool Search + prompt caching docs have had a conflict around `cache_control` on deferred tools. Do not score the disputed exact combination; teach the durable architecture instead.
- Forced `tool_choice: any` / named tool is not supported by every current model/configuration.
- Model names/specs/pricing are volatile. Prefer supplied constraints and measured trade-offs over memorized current tables unless the exact fact is intentionally tested with evidence.
- Retention / ZDR / HIPAA eligibility is feature-specific; do not generalize an organization-level agreement to every product feature.
- Session resume/fork restores conversation state, not proof that external repository/system state is still current.

## Current git/worktree caution

The worktree contains many accumulated modified/generated files and several temporary untracked files.

**Do not reset, clean, checkout, or regenerate broadly without first understanding the accumulated work.**

In particular, ignore/remove only with deliberate review:

- `.tmp-p7-027.patch`
- `.tmp_patch_p7027.py`
- `.tmp-root-leakage-tighten.py`
- `.tmp-validator10-fresh-launch.py`
- `.tmp-validator10-mock-size.py`
- `.tmp_replace_test.txt`

Generated dist hashes have also changed; do not use them as source-of-truth evidence.

## Exact restart sequence

1. Read this file.
2. Run:
   ```bash
   git status --short
   uv run python validation/architect/validate_course.py --only 5
   ```
3. Expect validator 05 to be PASS. If not, inspect `validation/architect/reports/05-key-defensibility.{json,md}` before making more content changes.
4. Foundation is **CLOSED 485/485**: `imported_en` 475/475 plus `multi_en` 10/10.
5. Professional **1.1-1.6 and 2.1-2.2 are CLOSED (93/425)**. Resume with **tasks 2.3 and 2.4 in parallel read-only passes**, applying edits serially.
6. Continue Professional tasks 2.5-7.3 without marking any task closed from prior targeted fixes alone.
8. Run a complete **Professional ccap/data/questions.json 1.1-7.3** thematic sweep, using the earlier targeted corrections as known hotspots rather than assuming those tasks are complete.
9. Run cross-bank stale/absolute scans and validator 05 after each small batch of edits.
10. When manual source-of-truth audit is genuinely complete, run the full architecture validation stack (course/redteam/stress/transfer/robustness/learnability/judgment/anti-slop), then rebuild generated course artifacts and rerun regressions.

## Final completion criteria

Do **not** declare the course ready merely because validator 05 is green.

Final readiness requires all of the following:

- Foundation active bank: 485/485 manually source-checked, including multi-select.
- Professional active bank: 425/425 manually source-checked.
- Correct-answer keys defensible against current official docs.
- Correct-answer explanations factual and current.
- Distractor explanations factual even when explaining why the option is wrong.
- No stale Claude Code / Agent SDK / Messages API / MCP / Managed-feature mixing.
- Absolute-language scan clean or deliberately justified.
- Current-doc volatile facts either removed from scored architecture questions or backed by current evidence.
- Validator 05 PASS with exact sensitive-set evidence coverage.
- Full validator suite PASS after the final content state.
- Generated Foundation/Professional guides, banks, exams, readiness pages rebuilt from the audited sources.
- Final learning-efficiency review confirms the Foundation -> Professional route remains the shortest defensible preparation path rather than a large but noisy question dump.
