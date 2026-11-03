# Current Claude product documentation review

Reviewed: 2026-11-03

Purpose: keep the training corpus aligned with current Claude behavior while preserving the official July 2026 exam blueprint as the exam-scope source of truth. When current product behavior and the exam snapshot use different terminology, the material teaches the current behavior and records the exam-snapshot difference instead of presenting stale behavior as universal.

## Reviewed surfaces

| Surface | Current official source | Reviewed conclusion |
|---|---|---|
| Message Batches API | https://platform.claude.com/docs/en/build-with-claude/batch-processing | Batch requests support tool use, all server tools, multi-turn message histories, and extended thinking. A batch request still cannot pause for an application-supplied client-tool result inside that same request; client-side tool continuation requires another request. |
| Tool choice | https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools | `auto`, `any`, `tool`, and `none` exist, but forced `any` / named-`tool` is not supported by every current model/configuration. Training material must not describe forced tool choice as universally available. |
| Tool search + prompt caching | https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool ; https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference | Current official pages conflict on whether a single deferred tool may itself carry `cache_control`: the tool-search page says this returns 400, while the general tool-reference page says tool properties compose. Scored material must not test this disputed exact combination. Teach the durable architecture instead: keep common tools eager, defer the long tail, and keep the stable cache prefix independent of changing deferred definitions. |
| Client tool loop | https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works | Client tools require the application loop: model emits `tool_use`, application executes, returns `tool_result`, and the conversation continues. |
| Agent SDK subagents | https://code.claude.com/docs/en/agent-sdk/subagents | Current SDK subagents are invoked through the `Agent` tool. `allowedTools` / `allowed_tools` should include `Agent` when delegation is to be auto-approved. Explicitly naming a defined subagent in the prompt is the documented explicit-invocation path and directly invokes it. |
| Agent SDK hooks | https://code.claude.com/docs/en/agent-sdk/hooks | `PostToolUse.updatedToolOutput` can replace output for any tool in current TypeScript and Python SDKs. Older `updatedMCPToolOutput` applies only to MCP tool output. |
| Agent SDK permissions | https://code.claude.com/docs/en/agent-sdk/permissions | `allowedTools` pre-approves matching tools; it does not constrain `bypassPermissions`. Deny rules and hooks are evaluated earlier and can still block. For a locked-down non-interactive surface, pair an allowlist with `dontAsk` rather than assuming `allowedTools` is a capability boundary. |
| Claude Code skills and custom commands | https://code.claude.com/docs/en/skills | Custom commands have been merged into skills. Existing `.claude/commands/*.md` files remain supported; `.claude/skills/<name>/SKILL.md` is the richer current form. |
| Claude Code sessions | https://code.claude.com/docs/en/cli-reference | `--continue`, `--resume`, and `--fork-session` are current CLI mechanisms. Resumed context can contain stale observations after the repository changes, so training should distinguish restoring context from re-validating state. |
| Claude Code bare mode | https://code.claude.com/docs/en/cli-reference | `--bare` exists. It skips auto-discovery of hooks, skills, custom commands, subagents, plugins, MCP servers, auto memory, and CLAUDE.md, while retaining Bash/read/edit tools and explicit additions. |
| Model specifications | https://platform.claude.com/docs/en/models/overview | Current model pages are the source of truth for context windows and knowledge cutoffs. Verified 2026-11-03: Sonnet 5 is 1M / Jan 2026 reliable cutoff; Haiku 4.5 is 200k / Feb 2025. Questions using model specs must be rechecked when the lineup changes. |
| Skills / scope | https://code.claude.com/docs/en/skills | Skill bodies load on use. Use them for repeatable procedures; keep durable project facts/instructions in CLAUDE.md or scoped rules. |
| Claude Code extension selection | https://code.claude.com/docs/en/features-overview | Current docs distinguish persistent CLAUDE.md context, scoped rules, on-demand Skills, isolated subagents, event-triggered hooks, and MCP external services. Subagents are for context isolation/parallel or specialized work; hooks are the mechanism when an action must run on every matching lifecycle event. Training should test the architectural trigger, not merely the feature name. |
| Prompting / agentic best practices | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | Current guidance starts from explicit success criteria/evals, uses clear constraints and diverse examples, parallelizes independent tool calls but sequences dependencies, and warns against blanket over-triggering/over-prompting on newer models. These are decision heuristics; model-specific behavior remains volatile and must not become timeless exam trivia. |
| MCP 2026-07-28 specification | https://modelcontextprotocol.io/specification/2026-07-28 | The current MCP core is stateless with self-contained requests and per-request capability information; the July 28 release also hardened authorization and moved several capabilities into extensions. This postdates or coincides with the July 2026 certification snapshot, so scored items should prefer durable architecture concepts unless a current-vs-snapshot distinction is explicit. |

## Changes required by this review

- Replace old Agent SDK `Task`-tool references with current `Agent`-tool terminology in active study material and scored questions.
- Correct the old scored item that claimed a named subagent prompt could not guarantee explicit invocation.
- Correct the old distractor rationale that claimed `--bare` did not exist.
- Replace the absolute claim that Message Batches cannot use multi-turn/tool workflows with the narrower client-side tool-result round-trip limitation.
- Keep `.claude/commands/` as supported legacy syntax, but teach Skills as the current unified mechanism.
- Qualify forced `tool_choice` guidance with model/configuration support instead of teaching it as universally available.
- Do not score the disputed exact interaction between `defer_loading` and `cache_control` on one tool while current official pages conflict. Test the stable-prefix / deferred-long-tail architectural decision instead.
- Do not teach the pre-2026 MCP handshake/session lifecycle as universal current behavior. Prefer durable MCP architecture concepts in scored items and explicitly label version-specific protocol behavior when it matters.
- Treat prompt engineering as one intervention layer after success criteria and evaluation are defined; do not make a larger prompt the default remedy for retrieval, permissions, tool contracts, or observability failures.
- Use the current Claude Code extension-selection model when writing architecture cases: persistent context, scoped rules, on-demand Skills, isolated subagents, event-triggered hooks, and MCP each solve different control/scope problems.

## Review policy

The official CCAR-F / CCAR-P exam guides define exam scope and blueprint. Current Claude documentation defines current product behavior. A product-sensitive claim is acceptable in scored material only when it is consistent with both, or when the material explicitly labels the exam-snapshot terminology and teaches the current implementation separately.
