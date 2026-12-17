# Foundation product-sensitive key scope review — 2026-12-17

Author-side comparison of the 22 detector-flagged key claims with current public first-party pages. This is not a blind review of all distractors, not a live SDK/CLI test, and not a semantic certification of the other 463 items. The 485-item ledger separately records structural and mapping checks. No held-out question, displayed option, correct choice, or membership was changed; two held-out **explanations only** were corrected for factual precision.

| IDs | Current supporting primary documentation | Key-scope finding |
|---|---|---|
| f1-001, f1-004, f1-078 | [SDK hooks, Outputs](https://code.claude.com/docs/en/agent-sdk/hooks); [runtime PostToolUse](https://code.claude.com/docs/en/hooks) | Cross-tool output replacement is supported; replacement shape must match. Revised f1-001 explanation: nonmatching shape may retain original output. |
| f1-056, f1-109 | [Stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) | Natural completion and pending tool execution are distinct; handle other stop reasons separately. |
| f1-057 | [SDK permission rules](https://code.claude.com/docs/en/agent-sdk/permissions) | Approval list does not remove unlisted capabilities; bare disallow can hide built-ins. |
| f1-085 | [CLI reference](https://code.claude.com/docs/en/cli-reference) | Print, session resume, and JSON output flags are supported. |
| f2-034 | [Thinking](https://platform.claude.com/docs/en/about-claude/models/extended-thinking-models); [Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) | Manual thinking/forced-tool incompatibility; distinguish supported adaptive configurations and model limitations. |
| f2-037, f2-056, f4-001, f4-024 | [Parallel tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use); [Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) | Exactly one forced call with parallel disabled on compatible models; named first call then auto is valid. Revised f2-056 explanation to distinguish emitting a call from executing it successfully. |
| f2-073 | [MCP, Local stdio server](https://code.claude.com/docs/en/mcp) | Project directory is injected into spawned server environment; wrapper reads it there. |
| f3-003, f3-014 | [Memory, Exclude specific CLAUDE.md files](https://code.claude.com/docs/en/memory) | Local settings can exclude files/rules using absolute path/glob patterns; managed file exception retained. |
| f3-022, f3-042 | [CLI reference](https://code.claude.com/docs/en/cli-reference); [SDK structured output](https://code.claude.com/docs/en/agent-sdk/structured-outputs) | JSON schema output validation and invalid-schema error supported; application distinguishes failure from business record. |
| f3-033 | [CLI reference](https://code.claude.com/docs/en/cli-reference) | Restricted/bare and explicit settings/tools address ambient configuration; managed policy and explicit extensions are not a complete isolation guarantee. |
| f3-095 | [CLI reference, disallowedTools](https://code.claude.com/docs/en/cli-reference) | Bare Bash deny removes corresponding built-in tool; stdin piping is not an authorization boundary. |
| f4-044, f4-071, f4-088 | [Message Batches, limitations and pricing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) | Count/size ceilings, asynchronous processing, expiration, discount; no fixed short latency guarantee. |

All 22 key claims remain supported **in their stated scenario scope**, after two explanation-only changes. Source mappings are still the 2026-12-16 snapshot; this follow-up records the 2026-12-17 key-scope check without pretending that additional material was re-reviewed. The legacy held-out forms remain internally exposed regression material, not independent psychometric instruments.
