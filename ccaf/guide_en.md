# Claude Certified Architect — Foundations

## How to use this material

Use the guide as a reference and reasoning source, not as something to memorize linearly.

1. Start with the task statement you are weakest on.
2. Read the relevant concept section and one worked example.
3. Explain the decision rule in your own words: **why this choice, why not the alternatives, and what constraint changes the answer?**
4. Solve a short drill without notes and read the rationale for every option.
5. Complete the related hands-on exercise when the task statement involves implementation or workflow design.
6. Re-test the same concept after a delay. Move on only when the error stops recurring.

## Two focused study sessions

1. Take a [20-item diagnostic](practical/ru.html?mode=exam&length=quick) without notes. Mark uncertain answers before seeing explanations. Sort misses by cause, including misread constraint, missing product fact, wrong decision boundary and time pressure. Treat a correct guess as unfinished work.
2. Start with the weakest high-weight domain. For each weak objective, explain the worked decision below and name one fact that would reverse it. Then solve the six cases below from memory. Follow up with [four-scenario practice](practical/scenario-en.html) for transfer. Separate practice rounds if attention falls.
3. Reserve a fresh 60-item form for a closed-book 120-minute run. A possible pace is 15 items every 27 minutes, leaving 12 minutes for review. These are elapsed-time checkpoints, independent of scenario boundaries. Record first attempts separately from repeats. Check whether each miss comes from the same unresolved rule before using another fresh form.

The [November exam guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf) defines scope. A [December candidate account](https://www.reddit.com/r/ClaudeCertified/comments/1yn3jza/i_did_both_ccarf_and_ccdvf_post_dec_7_the/) motivates testing whether a simpler solution already satisfies the constraints. Complexity alone never disqualifies an answer.

**Translate exam vocabulary into current product behavior.** The guide uses `Task` for delegation. Current [Agent SDK subagents](https://platform.claude.com/docs/en/agent-sdk/subagents) use `Agent`. Distinguish tool availability from permission to run it without a prompt. In [Claude Code Skills](https://code.claude.com/docs/en/skills), `allowed-tools` pre-approves listed tools. A strict read-only worker also needs a restricted tool set and enforcement. For session branches the guide uses `fork_session`. Check the SDK language and distinguish branching history from isolating files.

### Six short decisions

Give yourself 90 seconds per case. For each, say what you would do first and why the nearest alternative falls short. These are original variations on the six public scenario families.

1. **Support.** A verified user asks for an agent and mentions an incorrect charge. Should you investigate the charge before handing off, or pass on the verified facts immediately?
2. **Code generation.** The same generated edit violates a team convention in every fresh clone except your own. Do you fine-tune the prompt, add a hook, or check instruction scope first?
3. **Research.** A worker returns no rows after an authorized search. Another returns no rows because its credential expired. Can both be counted as negative evidence?
4. **Developer productivity.** A developer wants an experimental tool in one private project, while the rest of the team needs a common reviewed server. Which two scopes fit? What would change if the personal tool were needed in every project?
5. **Continuous integration.** A job exits after producing no structured result. The pull request contains no inline findings. Is it safe to mark the required review as successful?
6. **Extraction.** A strict schema produces a syntactically valid tax number for a receipt that contains none. Should the team increase retries, change the schema, or add an evidence check? Explain what each change can actually fix.

### Check the six decisions

1. Honor the explicit handoff request immediately. Include the verified context, reported problem, actions already taken and next step. Dissatisfaction without an explicit request could justify an attempted remedy.
2. Compare loaded instructions in a clean clone and on the author’s machine. Move the shared convention into version control. Add a deterministic check if compliance is mandatory.
3. Only the successful search supports a limited negative finding. Restore access or report an unresolved gap for the other branch. Preserve source, scope and timestamp for both.
4. Use local for one private project and project for the shared definition. Use user scope for personal access across projects. Keep tokens out of committed configuration.
5. Mark the review incomplete. Verify exit status, expected schema and coverage before accepting an empty findings list. A missing result cannot distinguish a clean review from a failed run.
6. Permit a missing value and validate each populated ID against source evidence. Strict formatting cannot establish truth. Retry a misplaced value when the source contains it. If the evidence is absent, request it or return the documented missing state.

## Exam facts

| Parameter | Official detail |
|---|---|
| Exam code | **CCAR-F** |
| Items | **60** |
| Formats | **Multiple-choice and multiple-response** |
| Time | **120 minutes** |
| Passing score | **720** on a 100–1000 scaled score |
| Scenario draw | **4 of 6** published scenarios per attempt |

The score is scaled. A raw practice percentage cannot be converted into a certified result. For multiple-response items, check the requested count and justify each choice independently.

## Current-product checkpoint before readiness

The exam-scope source of truth is the **[November 2026 Foundations Exam Guide v1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf)** (unchanged content blueprint from July; registration, identification and support updated). Current Claude documentation is used to resolve implementation details, not to expand the blueprint. Review this compact checkpoint once before a held-out form; do not turn it into a separate memorization course.

- **Session state:** resuming continues one persisted history; forking creates an independent session derived from existing history so the source remains unchanged. In the current Agent SDK this is exposed through session-fork APIs. In the current interactive CLI, `/branch` switches you into a conversation branch, while `/fork` sends a copy to a separate background session.
- **Loaded instructions:** when behavior differs across machines or sessions, verify which Memory files actually loaded before rewriting `CLAUDE.md`. Current Claude Code exposes that diagnostic through `/context all`; `/memory` is primarily the browse/edit interface for memory locations.
- **MCP environment expansion:** shared MCP configuration supports `${VAR}` and `${VAR:-default}` forms. The second form supplies an explicit fallback when the environment variable is unset.
- **CI capability control:** a non-interactive run still has tools unless they are restricted. Use permission policy or flags such as `--disallowedTools` when a pipeline must not have a capability.
- **Bash permission patterns:** a rule without `*` is an exact command match; `*` matches arbitrary text. `Bash(npm run migrate*)` therefore also matches `npm run migrate-cleanup`.
- **Interrupted subagents:** if a foreground subagent ultimately ends on a rate-limit, overload, or server error after already producing text, current Claude Code returns the partial text with an explicit cut-off/failure note rather than pretending the task completed.
## Official blueprint

| Domain | Weight |
|---|---:|
| 1. Agentic Architecture & Orchestration | **27%** |
| 2. Tool Design & MCP Integration | **18%** |
| 3. Claude Code Configuration & Workflows | **20%** |
| 4. Prompt Engineering & Structured Output | **20%** |
| 5. Context Management & Reliability | **15%** |

### Official task statements

#### Domain 1: Agentic Architecture & Orchestration

- Design and implement agentic loops for autonomous task execution
- Orchestrate multi-agent systems with coordinator-subagent patterns
- Configure subagent invocation, context passing, and spawning
- Implement multi-step workflows with enforcement and handoff patterns
- Apply Agent SDK hooks for tool call interception and data normalization
- Design task decomposition strategies for complex workflows
- Manage session state, resumption, and forking

#### Domain 2: Tool Design & MCP Integration

- Design effective tool interfaces with clear descriptions and boundaries
- Implement structured error responses for MCP tools
- Distribute tools appropriately across agents and configure tool choice
- Integrate MCP servers into Claude Code and agent workflows
- Select and apply built-in tools (Read, Write, Edit, Bash, Grep, Glob) effectively

#### Domain 3: Claude Code Configuration & Workflows

- Configure CLAUDE.md files with appropriate hierarchy, scoping, and modular organization
- Create and configure custom slash commands and skills
- Apply path-specific rules for conditional convention loading
- Determine when to use plan mode vs direct execution
- Apply iterative refinement techniques for progressive improvement
- Integrate Claude Code into CI/CD pipelines

#### Domain 4: Prompt Engineering & Structured Output

- Design prompts with explicit criteria to improve precision and reduce false positives
- Apply few-shot prompting to improve output consistency and quality
- Enforce structured output using tool use and JSON schemas
- Implement validation, retry, and feedback loops for extraction quality
- Design efficient batch processing strategies
- Design multi-instance and multi-pass review architectures

#### Domain 5: Context Management & Reliability

- Manage conversation context to preserve critical information across long interactions
- Design effective escalation and ambiguity resolution patterns
- Implement error propagation strategies across multi-agent systems
- Manage context effectively in large codebase exploration
- Design human review workflows and confidence calibration
- Preserve information provenance and handle uncertainty in multi-source synthesis

## Official scenario families

The current Exam Guide v1.1 defines six scenarios and draws four per attempt:

1. Customer Support Resolution Agent
2. Code Generation with Claude Code
3. Multi-Agent Research System
4. Developer Productivity with Claude
5. Claude Code for Continuous Integration
6. Structured Data Extraction

These scenario families are useful because they force the same task statement to be applied under different constraints. Do not memorize scenario answers; identify the governing constraint first.

---

# Official Documentation

| Resource | URL |
|---|---|
| **Claude API — Messages** | https://platform.claude.com/docs/en/api/messages |
| **Claude API — Tool Use** | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview |
| **Claude API — Message Batches** | https://platform.claude.com/docs/en/build-with-claude/batch-processing |
| **Claude Agent SDK — Overview** | https://platform.claude.com/docs/en/agent-sdk/overview |
| **Claude Agent SDK — Hooks** | https://platform.claude.com/docs/en/agent-sdk/hooks |
| **Claude Agent SDK — Subagents** | https://platform.claude.com/docs/en/agent-sdk/subagents |
| **Claude Agent SDK — Sessions** | https://platform.claude.com/docs/en/agent-sdk/sessions |
| **Model Context Protocol (MCP)** | https://modelcontextprotocol.io/ |
| **MCP — Tools** | https://modelcontextprotocol.io/specification/2026-07-28/server/tools |
| **MCP — Resources** | https://modelcontextprotocol.io/specification/2026-07-28/server/resources |
| **MCP — Servers** | https://modelcontextprotocol.io/docs/learn/server-concepts |
| **Claude Code — Documentation** | https://code.claude.com/docs/en/overview |
| **Claude Code — CLAUDE.md and Memory** | https://code.claude.com/docs/en/memory |
| **Claude Code — Skills (incl. slash commands)** | https://code.claude.com/docs/en/skills |
| **Claude Code — Hooks** | https://code.claude.com/docs/en/hooks |
| **Claude Code — Sub-agents** | https://code.claude.com/docs/en/sub-agents |
| **Claude Code — MCP Integration** | https://code.claude.com/docs/en/mcp |
| **Claude Code — GitHub Actions CI/CD** | https://code.claude.com/docs/en/github-actions |
| **Claude Code — GitLab CI/CD** | https://code.claude.com/docs/en/gitlab-ci-cd |
| **Claude Code — Headless (non-interactive mode)** | https://code.claude.com/docs/en/headless |
| **Prompt Engineering Guide** | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview |
| **Extended Thinking** | https://platform.claude.com/docs/en/build-with-claude/extended-thinking |
| **Anthropic Cookbook (code examples)** | https://github.com/anthropics/anthropic-cookbook |

---

# Architect decision rules

Use these as routing rules, not as slogans. The task statement and scenario constraint still decide the answer.

| Decision | Prefer | Reject when |
|---|---|---|
| Deterministic guarantee vs prompt guidance | Code, hooks, permissions, or preconditions for rules that must always hold | A prompt is being used to enforce a financial, security, legal, or safety invariant |
| Workflow vs agent | Workflow when the steps are known; agent when the path must be discovered dynamically | An agent is adding flexibility to a sequence you can already enumerate |
| Tool surface | The smallest tool set and narrowest capability that completes the task | Monitoring or confirmation is being used instead of removing unnecessary capability |
| Multi-agent decomposition | Independent, bounded work with explicit contracts and a coordinator that reconciles coverage | Subagents share hidden state, duplicate work, or return results with no completeness check |
| Structured output | Schema/tool enforcement plus validation and retry when downstream code depends on shape | Free-form text is parsed as if it were a contract |
| Context management | Preserve decision-critical facts, provenance, state, and uncertainty; discard bulk that can be recovered | Summaries erase numbers, dates, ownership, or source-level disagreement |
| Error handling | Propagate typed failure information and recover at the narrowest boundary | A failed subtask is silently dropped or converted into a confident final answer |
| Human review | Gate irreversible/high-consequence actions; sample lower-risk work by uncertainty and impact | A blanket human review step is added without a risk rule, or a risky action has no approval boundary |
| Architecture complexity | The simplest pattern that satisfies quality, reliability, latency, cost, and governance constraints | Multi-agent/RAG/agentic machinery is chosen because it is more sophisticated rather than necessary |
| Evaluation | Explicit success criteria, representative cases, and re-runs after every material change | A design change is accepted because an example "looks better" |

## Constraint-first reasoning

For every scenario, identify these before reading the options:

1. **What must be true?** The non-negotiable requirement.
2. **What failed?** The observed symptom or failure mode.
3. **Which boundary owns the failure?** Prompt, model, retrieval, tool, orchestration, policy, context, or human process.
4. **What is reversible?** Reversibility determines how much autonomy is safe.
5. **What is the smallest structural fix?** Prefer a fix at the failing boundary over monitoring, warnings, or downstream cleanup.
6. **What trade-off is explicitly named?** Quality, latency, cost, reliability, safety, or operability.

---

# Domain material


---

<a id="domain-1-material"></a>

# Domain 1: Agentic Architecture & Orchestration (27%)

## 1.1 Designing Agentic Loops for Autonomous Task Execution

**Worked decision.** Two lookups return in reverse order. Match their IDs and send both results in one user message. If the second call needs the first result, obtain that result before constructing the second call.

### Key knowledge:
- Agent loop lifecycle: send a Claude request, check `stop_reason` (`"tool_use"` vs `"end_turn"`), execute tools, return results for the next iteration
- Tool results are appended to the conversation history so the model can decide the next action
- Model-driven decision making (Claude chooses the next tool) vs hard-coded decision trees

### Key skills:
- For ordinary client tools, handle `stop_reason: "tool_use"` and finish a normal assistant turn on `"end_turn"`. Check the task result separately.
- Appending tool results to context between iterations
- Anti-patterns to avoid: parsing assistant text for completion, using arbitrary iteration limits as the primary stopping mechanism

**Follow the protocol.** In a stateless Messages loop, append the complete assistant `content` unchanged. For each client `tool_use`, check the name, arguments, permissions and dependencies. Execute independent authorized calls concurrently if useful. In the immediately following `user` message put all matching `tool_result` blocks before any text, pairing by `tool_use_id`. Report a denied or failed call as an error. Send the updated history and applicable tool definitions on the next request.

**Handle other stops.** On `max_tokens`, inspect for truncation and never execute a partial call. Retry an incomplete tool turn from the prior state with sufficient output budget. Handle `refusal` explicitly. For a server-tool `pause_turn`, continue with the returned assistant content as documented for that tool. Bound time, cost and retries, and record an incomplete outcome when the budget runs out.

## 1.2 Orchestrating Multi-agent Systems (Coordinator–Subagent)

**Worked decision.** A research report covers wind twice and omits geothermal. Compare assigned topics with the requested scope and send the missing branch to a worker. More reviewers of the existing report would still lack the evidence.

### Key knowledge:
- Hub-and-spoke architecture: the coordinator owns all inter-agent communication, error handling, and routing
- Subagents operate with isolated context—they do not automatically inherit the coordinator’s history
- Coordinator responsibilities: task decomposition, delegation, result aggregation, dynamic selection of subagents
- Risk of overly narrow decomposition by the coordinator

### Key skills:
- Split research coverage among subagents to minimize duplication
- Implement iterative refinement loops (coordinator evaluates synthesis and re-routes tasks)
- Route all communication through the coordinator for observability

**Choose the control flow.** A fixed approval sequence is easiest to test as a workflow. An investigation whose next query depends on evidence may justify an agent. Combine them by letting Claude investigate inside a fixed authorization and review process. Compare completion, latency and error rates on representative cases.

**Named workflow patterns** (all fixed, code-orchestrated calls to Claude):

| Pattern | When it fits |
|---|---|
| Chaining | A long prompt with many constraints that Claude keeps violating; split into focused sequential steps so each call attends to one concern |
| Routing | Input must be handled by a specialized pipeline — first call categorizes, then dispatch to the matching prompt/tools |
| Parallelization | One task split into independent sub-asks (evaluate each material separately); run concurrently, then aggregate |
| Evaluator-optimizer | Generate, grade and revise until the rubric passes or the iteration budget runs out |

**Choose tools at the right level.** A developer in a disposable worktree may need composable search and edit tools. A billing assistant needs a narrow refund operation with server-side checks. Compare the authority granted and the possible failure modes before exposing a general shell.

**Environment inspection.** After (and often before) an action, the agent needs a way to observe its result beyond the tool's return value — a screenshot after a click, a file read before a write. Without inspection the agent cannot gauge progress or recover from surprises; build it into the system prompt (for example, run a caption extractor on the generated video, then inspect the frames).

## 1.3 Configuring Subagent Calls, Context Passing, and Spawning

**Worked decision.** A worker must compare a contract with policy revision 8. Give it the clauses, revision and return schema. A filename is sufficient only if the worker has permission and a way to open that exact version.

### Key knowledge:
- The current Agent SDK invokes subagents through the `Agent` tool; include `"Agent"` in `allowedTools` when delegation should be auto-approved
- Give a normal isolated subagent the relevant task context explicitly. A session fork that starts from existing history is a different mechanism.
- `AgentDefinition` configuration: descriptions, system prompts, tool constraints
- Branch an existing session for an alternative investigation when the starting history is useful.

### Key skills:
- Supply required prior findings, including complete evidence when the worker must inspect it. Exclude unrelated history.
- Use structured formats to separate data from metadata when passing context
- Spawn independent subagents through separate `Agent` invocations so their contexts stay isolated
- Write coordinator prompts in terms of goals and quality criteria rather than step-by-step instructions

**Pass the minimum sufficient context.** Give each worker a goal, input excerpts or accessible references, scope, constraints, output format and evidence requirements. Separate source metadata from findings. Start independent tasks together and wait for prerequisite outputs before scheduling dependent tasks. In a hub-and-spoke design the coordinator reconciles failures and disagreements.

## 1.4 Implementing Multi-step Workflows with Enforcement and Handoff Patterns

**Worked decision.** A refund request cites a verified account but a different order owner. Reject the operation at the service boundary. A completed lookup is insufficient when the authorization is for another customer.

### Key knowledge:
- The difference between **programmatic enforcement** (hooks, preconditions) and **prompt guidance** for ordering a workflow
- When you need deterministic guarantees (e.g., identity verification before financial operations), prompts alone are insufficient
- Structured handoff protocols during escalation (customer ID, reason, recommended action)

### Key skills:
- Programmatic preconditions that block downstream calls until prior steps are complete (e.g., block `process_refund` until `get_customer` returns a verified ID)
- Decompose multi-aspect customer requests into separate items
- Produce structured summaries when escalating to a human

**Enforce the prerequisite.** The refund service verifies the authenticated actor, entitlement, order ownership and current limits before committing. A successful customer lookup alone proves none of these. Track separate requests independently, such as a damaged item and a request for a manager.

## 1.5 Agent SDK Hooks for Intercepting Tool Calls and Normalizing Data

**Worked decision.** A refund ceiling applies before money moves, so block the call before execution. Converting the receipt timestamp to ISO 8601 can happen after execution. Test the ceiling with the hook unavailable too.

### Key knowledge:
- Hook patterns (e.g., `PostToolUse`) to intercept tool results before the model consumes them
- Hooks that intercept outgoing calls to enforce compliance rules (e.g., block refunds above a threshold)
- A synchronous code hook can enforce a deterministic check on calls it covers. Coverage, trust and failure behavior matter.

### Key skills:
- `PostToolUse` hooks for normalizing data formats (Unix timestamps, ISO 8601, numeric status codes)
- Interception hooks to block policy-violating actions with redirection to escalation
- Put hard rules at the action boundary and test bypass routes, hook failure and timeout behavior.

**Choose the interception point.** A trusted synchronous `PreToolUse` hook can return `permissionDecision: "deny"` for a prohibited call. When rewriting inputs with `updatedInput`, supply the complete intended input and validate it. In supported Claude Code hooks `PostToolUse` can replace the result shown to Claude with `updatedToolOutput` matching the expected shape. A post-call transformation cannot reverse a payment. Enforce the limit in the payment service even if a hook is disabled or another client calls it.

## 1.6 Task Decomposition Strategies for Complex Workflows

**Worked decision.** Three known report sections can be prepared in parallel. Discovering which dependencies caused a failing build needs adaptive exploration. Use a fixed final step to verify that each proposed cause has evidence.

### Key knowledge:
- **Fixed pipelines** (prompt chaining) vs **dynamic adaptive decomposition** based on intermediate results
- Prompt chaining: sequential steps (analyze each file separately, then run an integration pass)
- Adaptive investigation plans that generate subtasks based on what was discovered

### Key skills:
- Use prompt chaining for predictable multi-aspect reviews; use dynamic decomposition for open-ended investigations
- Split large code reviews into per-file analysis plus a separate cross-file integration pass
- Decompose open-ended tasks: map structure first, then build a prioritized plan

**Fixed vs. dynamic decomposition.** Choose a fixed pipeline (prompt chaining) when the structure is known up front and reproducibility matters — per-file review then an integration pass, or extraction → validation → enrichment. Choose dynamic adaptive decomposition when the scope only becomes clear as you work: map structure first, let the findings set the next task, and re-plan when a dependency surfaces. For large reviews, the per-file-then-integration split is what prevents attention dilution — a single pass over many files produces deep analysis for some files and shallow for others, and flags a pattern in one file that it ignores in another.

## 1.7 Session State, Resuming, and Forking

**Worked decision.** A fix landed overnight. Resume and re-read the changed files if the investigation is still relevant. For two competing patches, fork the history and isolate writes in separate worktrees.

### Key knowledge:
- `--resume <session-name>` to continue named sessions
- Fork a session to create an independent conversation branch from existing history.
- The importance of informing the agent about file changes when resuming sessions
- A new session with a structured summary can be more reliable than resuming with stale results

### Key skills:
- Use `--resume` to continue named investigation sessions
- Compare approaches from a common baseline, isolating filesystem changes separately.
- Choose between resuming (context still current) vs starting a new session (results stale)

**Resume, fork or start fresh.** In Claude Code, `--resume <session>` continues a saved history. Combine it with `--fork-session` to use a new session ID. Check the [SDK session interface](https://platform.claude.com/docs/en/agent-sdk/sessions) for language-specific options. Re-read changed files on resume. Use separate worktrees for parallel edits. Start fresh with a compact factual handoff if old assumptions would dominate the next task.

---

<a id="domain-2-material"></a>

# Domain 2: Tool Design & MCP Integration (18%)

## 2.1 Designing Tool Interfaces with Clear Descriptions

**Worked decision.** Two tools accept a string. Describe one as a lookup by internal ID and the other as a search by email returning multiple candidates. Test a valid ID and a shared address to distinguish the routes.

### Key knowledge:
- Tool descriptions are the **primary mechanism** an LLM uses to select tools; minimal descriptions lead to unreliable selection
- The importance of including input formats, example queries, edge cases, and applicability boundaries
- Ambiguous or overlapping descriptions cause misrouting
- System prompt wording can create unintended associations with tools

### Key skills:
- Write descriptions that clearly distinguish each tool from similar alternatives
- Rename tools to eliminate functional overlap (e.g., `analyze_content` -> `extract_web_results`)
- Split general-purpose tools into specialized ones with clear input/output contracts

**Writing the description.** The description is the selection mechanism, so make it discriminate: state what the tool does, what it returns, the input format with an example value, edge cases, and — critically — *when to use this tool versus a near-twin*. If `analyze_content` and `analyze_document` read alike, the model will misroute; either rename to eliminate the overlap (`analyze_content` → `extract_web_results`) or split a general tool into specialized ones with distinct contracts. Watch the system prompt too: a line like “always verify the customer” can bias the model toward `get_customer` even when it is unnecessary. When an MCP tool overlaps a built-in (your `search_code` vs `Grep`), spell out the concrete advantage only your tool provides, or the model defaults to the built-in.

## 2.2 Implementing Structured Error Responses for MCP Tools

**Worked decision.** A search for an order succeeds with no matches. Ask for the order number. A timeout instead calls for a bounded retry, because it supplied no evidence about the order.

### Key knowledge:
- The `isError` flag in MCP tool responses
- The difference between **transient errors** (timeouts), **validation errors** (bad input), **business errors** (policy violations), and **access/permission errors**
- Generic errors ("Operation failed") prevent correct recovery decisions
- The difference between retryable and non-retryable errors

### Key skills:
- Return structured metadata such as `errorCategory` (transient/validation/permission), `isRetryable`, and a human-readable message
- Use `retryable: false` for business-rule violations with clear user-facing explanations
- Retry transient failures within budget when safe. Propagate unresolved failures, including exhausted retries.
- Distinguish access failures (retry decision) from valid empty results (no matches)

**Distinguish two error layers.** A tool execution failure in MCP can return `isError: true` and useful detail in `content`. Fields such as `errorCategory`, `isRetryable` and partial results are an application convention. A malformed protocol request belongs to the JSON-RPC error path. When bridging a failed tool execution to Messages, return the corresponding `tool_result` with `is_error: true`. A valid search with zero matches is a success.

## 2.3 Allocating Tools Across Agents and Configuring `tool_choice`

**Worked decision.** One of three approved lookup tools must run. Use supported forced-any selection. If identity verification must happen first, expose only that tool and gate the rest on a verified result.

### Key knowledge:
- Too many tools per agent (e.g., 18 instead of 4–5) **reduces** tool selection reliability
- Agents with tools outside their specialization tend to misuse them
- Scoped tool access: only role-relevant tools plus a limited set of cross-role utilities
- Messages `tool_choice` objects include `{"type":"auto"}`, `{"type":"any"}`, `{"type":"tool","name":"..."}` and `{"type":"none"}` where supported.

### Key skills:
- Restrict each subagent’s toolset to what is relevant for its role
- Replace general tools with constrained alternatives (e.g., `fetch_url` -> `load_document`)
- On compatible configurations `tool_choice: {"type":"any"}` requires a call on an ordinary successful turn. Handle refusal, truncation and execution errors separately.
- Force a specific tool to ensure execution order

**Scope and selection.** Remove overlapping tools and measure selection errors. A document worker may need only `load_document` restricted to approved IDs. Use `{"type":"auto"}` for optional calls and `{"type":"tool","name":"extract_metadata"}` for a specific tool when supported. With [parallel tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) disabled via `{"type":"any","disable_parallel_tool_use":true}` expect one call on a successful forced turn. Validate prerequisites in application state before enabling the next step.

## 2.4 Integrating MCP Servers into Claude Code and Agent Workflows

**Worked decision.** One experimental server belongs to a developer in a single repository. Choose local scope. Share the stable team server through project configuration and keep credentials out of version control.

### Key knowledge:
- Claude Code MCP scopes are local (private to this project), project (shared `.mcp.json`) and user (personal across projects).
- Environment variable substitution in `.mcp.json` (e.g., `${GITHUB_TOKEN}`) for secret management
- Clients can discover tools from multiple servers. Actual loading, exposure and authorization depend on the client and policy.
- MCP resources as “content catalogs” (task summaries, database schemas) to reduce exploratory tool calls

### Key skills:
- Configure shared MCP servers in project `.mcp.json` with env-var-based tokens
- Keep personal/experimental servers in `~/.claude.json`
- Prefer community MCP servers over custom servers for standard integrations

**Connect and discover.** An MCP host manages client connections to servers. A client lists tools with `tools/list` and invokes a selected tool with `tools/call`. The [standard transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) are stdio and Streamable HTTP. A custom transport needs compatible endpoints. A client may defer loading a tool definition. Discovery alone grants no permission.

**Check the protocol revision.** Older traces can show an `initialize` handshake. Under [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog) each request carries protocol version and client capabilities in `_meta`. A client can call `server/discover` up front to learn the supported versions and capabilities. The initial handshake is no longer part of that revision. For questions about Claude Code configuration, focus on what the client exposes and who can use it.

**Share the right configuration.** In [Claude Code](https://code.claude.com/docs/en/mcp), local is the default and is stored under the project path in `~/.claude.json`. User scope uses the same file across projects. Commit reviewed project definitions in `.mcp.json` with environment references such as `${GITHUB_TOKEN}`. Each developer supplies credentials separately.

**Select the primitive.** A tool performs an operation such as searching orders. A resource exposes context at a URI, for example a schema read via `resources/read`. A resource template parameterizes the URI. A prompt provides a reusable message template the client can offer to a user. Inspect declared capabilities and test list, read and call behavior in a compatible client.

## 2.5 Selecting and Applying Built-in Tools (Read, Write, Edit, Bash, Grep, Glob)

**Worked decision.** To migrate a renamed method, locate references with Grep, inspect callers with Read and change verified sites with Edit. Glob alone misses references inside unrelated filenames.

### Key knowledge:
- **Grep**: search within file contents (function names, error messages, imports)
- **Glob**: find files by name/extension patterns
- **Read/Write**: full-file operations; **Edit**: precise changes via unique text matches
- If Edit fails due to non-unique matches, fall back to Read + Write

### Key skills:
- Use Grep for content search and Glob for file discovery by patterns
- Build understanding incrementally: Grep entry points, then Read to trace flows
- Trace function usage through wrapper modules

**Choosing among Read/Write/Edit/Bash/Grep/Glob.** `Glob` finds files by name or pattern (`**/*.test.tsx`); `Grep` searches *inside* files (a function name, an error string, an import). Investigate incrementally — `Grep` an entry point, `Read` the hits, `Grep` the usages, `Read` the callers — rather than reading everything at once. `Edit` makes a precise replacement via a unique text match; when the match is not unique, fall back to `Read` the whole file, modify it, and `Write` it back. `Bash` runs shell (git, tests, build) and is the escape hatch when no file tool fits.

**Identify the executor.** Claude Code provides local tools in its execution environment. With the Messages API, a predefined schema can still require client implementation, as with the text editor. Server tools such as web search execute on the provider side. Check supported versions, data access, network limits and applicable charges before choosing the execution environment.

---

<a id="domain-3-material"></a>

# Domain 3: Claude Code Configuration & Workflows (20%)

## 3.1 Configuring CLAUDE.md with Hierarchy, Scope, and Modular Organization

**Worked decision.** Only the original author sees the lint convention because it lives in user memory. Move the team rule into version control, test in a fresh clone and use CI to enforce it.

### Key knowledge:
- CLAUDE.md hierarchy: user (`~/.claude/CLAUDE.md`), project (`.claude/CLAUDE.md` or root `CLAUDE.md`), and directory-level (CLAUDE.md in subdirectories)
- User-level settings apply only to one user and are not shared via VCS
- `@path` syntax for referencing external files (e.g., `@./standards/coding-style.md`) to modularize CLAUDE.md
- The `.claude/rules/` directory for topic-focused rule files instead of a monolithic CLAUDE.md

### Key skills:
- Diagnose hierarchy issues (a new team member misses instructions because they are user-level instead of project-level)
- Use `@path` (e.g., `@./standards/testing.md`) to selectively include standards in each package’s CLAUDE.md
- Split large CLAUDE.md into multiple `.claude/rules/` files (testing.md, api-conventions.md, deployment.md)

**Instruction scope.** Shared conventions belong in a versioned project file. Personal preferences belong in user memory. A nested `CLAUDE.md` loads on demand as Claude works in that subtree. Its `@` imports consume context when the importing file loads. Keep global instructions short. Protect the main branch in the repository service and add local pre-call checks for early feedback.

## 3.2 Creating and Configuring Custom Slash Commands and Skills

**Worked decision.** A lengthy log analysis should return only findings. Run a forked skill with a scoped worker. Pre-approving Read alone leaves other capabilities to the surrounding policy.

> **Exam snapshot vs current Claude Code.** The CCAR-F Exam Guide v1.1 names both custom slash commands and Skills. Current Claude Code has merged custom commands into Skills: a project Skill lives at `.claude/skills/<name>/SKILL.md` and can be invoked as `/<name>`. Existing Markdown files under `.claude/commands/` still work as a legacy command format, but current documentation recommends Skills for new reusable workflows.

### Key knowledge:
- **Current project workflow:** `.claude/skills/<name>/SKILL.md`, committed with the repository when the team should share it
- **Current personal workflow:** `~/.claude/skills/<name>/SKILL.md`
- **Legacy/exam-snapshot format:** `.claude/commands/<name>.md` still creates the same slash-invoked command, but lacks the richer supporting-file structure of a Skill
- Skill frontmatter can control invocation, tool access, argument hints, and isolated subagent execution
- `context: fork` runs the skill in a separate subagent context. `allowed-tools` pre-approves the listed tools. Check `disallowed-tools` for restrictions while the skill is active and enforce durable policy separately.

### Key skills:
- Prefer a project Skill for a new reusable team workflow; recognize `.claude/commands/` when the exam or an existing repository uses the older format
- Choose project vs personal scope from who should receive the workflow, not from where it was first authored
- Use isolation when verbose intermediate work should not consume the main context
- Restrict tool access when the workflow contract does not require mutation or shell execution

**Package reusable work.** Put the trigger and purpose in the skill description. The body provides the procedure when invoked. Keep optional examples and scripts in referenced files so the worker can load them when needed. Test discovery on a matching and a near-miss task.

**Review plugin privileges.** Inspect the source, dependencies, hooks, scripts and configured servers before installation. Code run by a plugin can use the privileges available to that process. Check all matching hooks and restrict credentials and network access independently.

## 3.3 Using Path-specific Rules for Conditional Convention Loading

**Worked decision.** A test under the API directory can match both API and test rules. Inspect both in a fresh session. If they conflict, narrow the globs or reconcile the instructions.

### Key knowledge:
- `.claude/rules/` files can include YAML frontmatter `paths` to activate rules based on glob patterns
- A path-scoped rule can load on a matching read, write or edit. It is an instruction, with no enforcement guarantee.
- Glob-based path rules can be preferable to directory-level CLAUDE.md when conventions apply across many directories (e.g., tests)

### Key skills:
- Create `.claude/rules/` files with `paths: ["terraform/**/*"]` to load only when working on matching files
- Use glob patterns (`**/*.test.tsx`) to apply conventions by file type regardless of location
- Prefer path-specific rules over directory-level CLAUDE.md when conventions span the codebase

**When a rule loads.** A rule with `paths: ["terraform/**/*"]` loads on matching `Read`, `Write` or `Edit` calls and certain simple Bash reads such as `cat` on one file. A shell mutation such as `sed -i` may bypass loading. Put universal instructions in unconditional rules and mandatory checks in CI. See [Claude Code memory](https://code.claude.com/docs/en/memory).

## 3.4 Deciding When to Use Planning Mode vs Direct Execution

**Worked decision.** Renaming a label with a snapshot test is a bounded edit. Renaming a public field used by unknown clients merits a dependency survey and compatibility plan before editing.

### Key knowledge:
- **Planning mode**: for complex tasks with large changes, multiple viable approaches, and architectural decisions
- **Direct execution**: for simple, well-understood changes (e.g., adding a single validation)
- Planning mode enables safe exploration of the codebase before making changes
- Explore subagent isolates verbose discovery output

### Key skills:
- Use planning mode for tasks with architectural consequences (microservices, migrations touching 45+ files)
- Use direct execution for fixes with a clear stack trace and a single file
- Use Explore subagent to prevent context-window exhaustion in multi-phase tasks
- Combine approaches: plan for discovery, then execute for implementation

**Plan and verify.** Use plan mode to investigate dependencies and propose a change before editing. Review the assumptions, affected interfaces and tests. For a small specified edit with a clear check, direct execution may be cheaper. Use worktrees to isolate parallel file changes. A conversation checkpoint cannot undo an external deployment.

## 3.5 Iterative Refinement for Progressive Improvement

**Worked decision.** An output is almost correct except for ambiguous dates. Supply two contrasting examples with the expected locale and test a new ambiguous date. A broader rewrite risks unrelated regressions.

### Key knowledge:
- Concrete input/output examples are the most effective way to communicate expectations
- **Test-driven iteration**: write tests first, then iterate based on failures
- The “interview” pattern: Claude asks questions to surface non-obvious design considerations
- When to provide all issues in one message (interdependent) vs sequentially (independent)

### Key skills:
- Provide 2–3 concrete input/output examples to clarify transformation requirements
- Build test sets with expected behavior, edge cases, and performance requirements before implementation
- Use the interview pattern to surface design aspects (cache invalidation, failure modes)
- Provide concrete test cases with sample inputs and expected outputs for edge cases

**Iterate against an evaluation set.** Collect representative inputs, edge cases and known failures. Synthetic cases can extend coverage after independent review. Keep an unseen set separate from prompt development. Grade the same inputs before and after each change and check regressions by failure type.

**Grader types.**

| Grader | What it checks | Notes |
|---|---|---|
| Code | Programmatic: length, substring presence, JSON/Python/regex syntax (parse the AST or regex) | Fast, deterministic; returns a score |
| Model | Another Claude call judges quality, instruction-following, completeness | Most flexible; ask for **strengths, weaknesses, and reasoning** alongside the score, not just a number — a bare 1–10 collapses to safe middle values |
| Human | A person rates the outputs | Most flexible, slowest and most tedious |

Feed the grader the task, the generated output, and explicit **solution criteria** (“a good solution includes…”) so it judges against a standard. After applying any prompt-engineering technique, re-run the eval to confirm it actually improved — never assume.

## 3.6 Integrating Claude Code into CI/CD Pipelines

**Worked decision.** The review process exits without a parseable findings object. Mark the review incomplete and block the merge if the check is required. Only a validated empty findings list means no issues were reported.

### Key knowledge:
- The `-p` (or `--print`) flag for non-interactive mode in automated pipelines
- `--output-format json` and `--json-schema` for structured output in CI
- Confirm which project instructions and settings the CI invocation actually loads, especially in minimal modes.
- An isolated reviewer can reduce anchoring on the author’s assumptions. Verify its findings independently.

### Key skills:
- Run Claude Code in CI with `-p` to avoid hanging on interactive input
- Use `--output-format json` + `--json-schema` for structured results (e.g., inline PR comments)
- Include prior review results when re-running after new commits (report only new/unfixed issues)
- Document testing standards and available fixtures in CLAUDE.md to improve test generation quality
- Include existing test files in context when generating new tests to avoid duplication and keep style consistent

**Run in CI.** `claude -p` or `--print` supports non-interactive use. Pair `--output-format json` with `--json-schema` where supported. Check the exit code, error status and `structured_output` before using the result. Treat missing output or a denied required tool as an incomplete review. An SDK can also drive the workflow.

**Unattended permissions.** In `dontAsk`, calls that would normally prompt are generally denied, so pre-approve only necessary operations. `auto` uses safety classification where available and cannot certify correctness. `bypassPermissions` skips ordinary prompts and is inappropriate for untrusted jobs with credentials. Isolate the runner, restrict the tools and require separate tests. See [permission modes](https://code.claude.com/docs/en/permissions).

**Separate review and merge.** A hosted reviewer can annotate a pull request. A workflow in your own CI gives you control over triggers, credentials, output validation and required checks. Keep release authority separate from review findings.

**Scheduled work.** For a routine that runs without a developer present, specify the repository, branch, trigger, allowed actions, credentials and failure notification. Verify the actual branch policy and effective permissions in the target environment.

**Verifying a run you did not watch.** Scale the checking to how little supervision the run had. Read the change, not the account of it: `git diff` is the evidence, and a confident summary can coexist with an edit to a file that was never in scope. Treat "tests pass" as a claim until something independent confirms it — a `Stop` hook that gates completion on the real result makes it unskippable, and returning exit code 2 hands the failure back for repair without your involvement. When the stakes justify it, add a **cold second opinion**: hand the diff to a reviewer that never saw the build — a separate session or subagent, carrying none of the original context. Independence is the mechanism, because a reviewer holding the reasoning that produced the code inherits its blind spots.

---

<a id="domain-4-material"></a>

# Domain 4: Prompt Engineering & Structured Output (20%)

## 4.1 Designing Prompts with Explicit Criteria to Improve Accuracy

**Worked decision.** A reviewer flags every changed comment. Require a specific conflict with executable behavior and a cited line. A stylistic rewrite should then be a negative test case.

### Key knowledge:
- Explicit criteria are more effective than vague instructions (e.g., “flag comments only when they contradict code” vs “check comment accuracy”)
- Generic guidance like “be more conservative” works worse than concrete categorical criteria
- The effect of false positives on developer trust: high false-positive rates in some categories undermine trust in accurate categories

### Key skills:
- Define review criteria: what to report (bugs, security) vs what to ignore (minor style)
- Temporarily disable categories with high false-positive rates
- Define explicit severity criteria with code examples for each level

**First line, specificity, structure.** The first line carries the most weight: lead with an action verb and the task (“write three paragraphs explaining how solar panels work”), not a hedge (“can you help me with something about solar panels?”). Then be specific in one of two ways — list **attributes** the output should have (length, structure, required elements) for almost any prompt, or list **steps** for a complex problem where you want to force Claude to consider viewpoints it otherwise would not. Wrap large or interpolated content in **XML tags** (`<sales_records>…</sales_records>`, `<doc>…</doc> <instructions>…</instructions>`) so Claude can tell where one block ends and another begins — this matters most when you paste in many pages.

**Sampling settings depend on API version.** Older supported configurations can lower temperature to reduce variability, without ensuring determinism. On [Messages API version 2026-10-21](https://platform.claude.com/docs/en/api/migration-2026-10-21), sending `temperature`, `top_p` or `top_k` returns a request error. Use explicit criteria, examples and measured evaluations.

**Role via system prompt.** A system prompt sets role and tone (“you are a patient math tutor; give hints, not the answer”) and applies to every turn; without it, Claude defaults to a helpful-but-generic style.

## 4.2 Using Few-shot Prompting to Improve Output Consistency

**Worked decision.** A classifier confuses cancellations with refund inquiries. Show two messages differing only in whether cancellation was requested. Hold back a paraphrase to check transfer.

### Key knowledge:
- Few-shot examples teach desired behavior and ambiguous cases; use Structured Outputs when exact schema conformance is required
- Few-shot can demonstrate handling of ambiguous cases (tool selection, gaps in test coverage)
- Few-shot helps the model generalize to new patterns rather than just repeating defaults
- Few-shot can reduce hallucinations in extraction tasks

### Key skills:
- Provide 2–4 targeted examples for ambiguous scenarios with rationale
- Include few-shot examples that demonstrate the output format (location, issue, severity, suggested fix)
- Provide examples that distinguish acceptable code patterns from real issues
- Provide examples of correct extraction from documents with different structures

**How to write a few-shot example.** State explicitly “here is an example with a sample input and an ideal output,” then wrap the input and output in XML tags. Use multi-shot for **corner cases** (sarcasm, ambiguous intents) and add a line of context (“be especially careful with tweets that contain sarcasm”) right before the example that demonstrates it. For complex output formats, one fully-worked example teaches the structure faster than describing it. A high-value source of examples is your own eval: copy a test case the grader scored highly, and include a sentence on *why* it is ideal — the reasoning reinforces the target, not just the shape.

## 4.3 Enforcing Structured Output with `tool_use` and JSON Schemas

**Worked decision.** An invoice contains no tax ID. A required nullable field can represent this as null. A valid string still needs a source check because a schema cannot prove that the ID appears on the invoice.

### Key knowledge:
- Tool definitions describe input schemas; strict tool use (`strict: true`) enforces schema-valid tool inputs on successful calls. JSON outputs (`output_config.format`) enforce the response schema. Neither guarantees factual correctness.
- Use `{"type":"auto"}` for optional calls and `{"type":"any"}` for a required call on supported configurations.
- Strict JSON Schemas eliminate syntax errors but do not prevent semantic errors (totals don’t add up; values in wrong fields)
- Schema design: required vs optional fields; enums with “other” plus a detail string for extensibility

### Key skills:
- Define extraction tools with JSON Schemas and parse data from `tool_use` results
- Where supported, set `tool_choice` to `{"type":"any"}` and use `strict: true` on tool definitions separately for schema conformance.
- Where supported, select a specific tool with `tool_choice: {"type": "tool", "name": "extract_metadata"}`; otherwise orchestrate prerequisites explicitly
- Make fields optional/nullable when the source may not contain information to avoid fabricating values
- Use enum values like `"unclear"` and `"other"` plus detail fields for extensible categorization

**Read the right field.** With client tool use, read `input` from each complete `tool_use` block. A `tool_result` is what the client sends back after execution. For a structured final response without an action, consider `output_config.format`. Validate business rules, authorization and evidence in either case. Check [tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use) and [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) for supported configurations.

**Formatting aids.** Older examples may use assistant prefill or stop sequences. Support varies by model and API version. Use a supported structured output mechanism when downstream code needs schema conformance.

**“Batch tool” ≠ Message Batches API.** A **batch tool** is an application-level tool that groups several operations behind one interface. The **Message Batches API** is an asynchronous API path for processing many independent Messages requests. Do not use one concept as a substitute for the other.

## 4.4 Implementing Validation, Retries, and Feedback Loops for Extraction Quality

**Worked decision.** Items sum to 145 and the invoice shows 150. Check for tax, shipping and discounts before retrying. If a missing appendix is the only evidence, request it or route the case for review.

### Key knowledge:
- Retry-with-error-feedback: include concrete validation errors in the retry prompt to guide corrections
- Retries are ineffective when the information is simply absent from the source
- Feedback loop design: track the pattern that triggered a finding (`detected_pattern`)
- Distinguish invalid JSON, schema violations and semantically incorrect values. Ordinary tool use alone does not enforce the schema.

### Key skills:
- Follow-up prompts with the original document, an incorrect extraction, and specific validation errors
- Identify when retry will be ineffective (the required info is only in an external document)
- Include `detected_pattern` fields in findings to analyze false positives
- Design self-correction by extracting both `calculated_total` and `stated_total` to detect discrepancies

**Retry with the error in the prompt.** On a failed validation, resend the original document, the incorrect extraction, and the *specific* error (“`total`=150 but `sum(line_items)`=145; re-check”) — the model can re-check arithmetic and fix placement, but it cannot conjure information that is absent from the source, so do not retry forever. Self-correction is the same idea turned inward: extract both a `stated_total` and a `calculated_total` and flag the conflict for downstream handling.

**Thinking and latency.** If the failure requires more reasoning, compare supported thinking modes and effort levels on hard cases. Some models use adaptive thinking, while others accept a manual budget. Check compatibility with forced tool selection. During a tool loop preserve the returned assistant content including required signed blocks. Extra reasoning cannot recover missing source data.

## 4.5 Designing Efficient Batch Processing Strategies

**Worked decision.** Of 100 requests, 96 succeed, three expire and one has invalid input. Preserve the 96, correct the malformed request and requeue the unresolved IDs only if the deadline permits.

### Key knowledge:
- The Message Batches API discounts eligible model usage by 50%. Unfinished requests can expire after 24 hours. Budget for failures and any separate tool charges.
- Batch processing is suitable for non-blocking tasks (overnight reports, audits) and not suitable for blocking tasks (pre-merge checks)
- Batch requests can include multi-turn message histories and tool use. The important boundary is **interactive client-side tool execution**: one batch request cannot stop and wait for your application to execute a client tool and send a `tool_result` back into that same request. Server-side tools can run inside the batch worker.
- `custom_id` fields correlate request/response within batches

### Key skills:
- Use synchronous API for blocking checks; use Batch API for overnight/weekly workloads
- For a 30-hour target, a four-hour queue plus 24 hours of processing leaves two hours for collection and recovery. Expiration can still cause a missed deadline.
- Reconcile results by `custom_id`, correct invalid inputs and retry only eligible unresolved items within the remaining budget.
- Iterate on prompts using a sample before running large-scale processing

**Batch recovery.** Submit independent requests asynchronously. A request can contain prior turns and supported tools. If it returns a client tool request, your application must execute the call and submit a follow-up separately. Once processing ends, inspect each result for success, error, cancellation or expiration. Completion of the batch says nothing about the success of any individual request. See [batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing).

## 4.6 Designing Multi-instance and Multi-pass Review Architectures

**Worked decision.** Each module passes its local review but one writes cents and another reads euros. Compare the producer and consumer contracts in an integration pass and add a unit conversion test.

### Key knowledge:
- Self-review limitations: the model retains its reasoning context and is less likely to challenge its own decisions
- Independent review instances (without generation context) are better at finding subtle issues
- Multi-pass review: per-file local analysis plus a cross-file integration pass to avoid attention dilution

### Key skills:
- Use a second independent Claude instance to review changes without generation context
- Split multi-file reviews into per-file passes plus integration passes for cross-file dataflow analysis
- Use verification passes with self-rated confidence to route reviews in a calibrated way

**Separate generation and review.** Give a fresh reviewer the requirements, diff, relevant dependencies and rubric. A file-level pass can find local bugs but miss cross-file contracts. Add an integration pass and verify findings with tests or human review. Compare precision and recall on labeled defects before deciding whether the extra pass pays for itself.

---

<a id="domain-5-material"></a>

# Domain 5: Context Management & Reliability (15%)

## 5.1 Managing Conversation Context to Preserve Critical Information

**Worked decision.** A long return case loses the exact purchase date. Store the date with its source outside the running summary, then reintroduce it for eligibility decisions. A longer cache lifetime cannot restore an omitted date.

### Key knowledge:
- Risks of progressive summarization: numeric values, percentages, and dates get condensed into vague summaries
- Important details in the middle of long inputs may receive less attention. Keep a compact index and test retrieval of critical facts.
- Tool outputs can accumulate in context disproportionately to relevance (40+ fields when 5 are needed)
- In a stateless Messages request supply the relevant prior turns, preserving required tool-call and result sequences. Maintain durable facts separately.

### Key skills:
- Extract transactional facts into a persistent “case facts” block outside the summarized history
- Trim verbose tool outputs down to relevant fields
- Place key findings at the beginning of aggregated data with explicit section headings
- Require subagents to include metadata (dates, sources) in structured outputs

**Where context actually leaks.** Three failure modes: progressive summarization drops numbers, percentages, and dates into vague prose (“about”, “roughly”); the **lost-in-the-middle** effect means findings buried in the middle of a long input get missed; and tool results accumulate (40 fields returned when 5 matter). Counter with a persistent **case-facts block** re-injected every turn, `PostToolUse` trimming of verbose results to the fields you need, and key findings placed at the *top* of any aggregated block.

**Cache repeated context.** The default cache lifetime is five minutes and hits refresh it. An optional one-hour lifetime has a higher write price. The minimum cacheable prefix depends on the model. For explicit caching place `cache_control` after a stable prefix in tools, system, messages order. Changes earlier in the prefix can invalidate later reuse. Check actual cache creation and read tokens in usage. A cache hit reduces repeated processing but the prefix still occupies context. It cannot replace durable case state. See [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).

**Files API and PDF/document content — move bulk out of the request.** Two API features keep large or repeated content from bloating every request. The **Files API** lets you upload a file (PDF, image, text, CSV) once and receive a **file ID** in a file-metadata object; later requests reference the file by ID inside the content block instead of re-encoding raw base64 each turn — the same file, referenced across many turns, is the context-efficiency counterpart to caching stable text. **PDF support** is a content-block matter: send a `document` block with `media_type: "application/pdf"` (and the file bytes or the file ID) rather than an `image` block; Claude reads the PDF’s text directly, which is what makes **Citations** (see 5.6) able to point at specific pages. The Files API also feeds the **code execution** tool: a `container_upload` block injects an uploaded file into the isolated container, and any plot or output Claude generates comes back as a file ID you download — bulk goes in by ID, results come out by ID, and nothing large is ever inlined twice.

## 5.2 Designing Effective Escalation Patterns and Resolving Ambiguity

**Worked decision.** “This is frustrating” invites an authorized remedy. “Connect me to a person” triggers immediate handoff under the stated policy. Avoid requiring a second request.

### Key knowledge:
- Suitable escalation triggers: explicit request for a human, policy gaps/exceptions, inability to make progress
- Immediate escalation (explicit request) vs attempt-to-resolve (within agent scope)
- Sentiment analysis and model confidence self-ratings are unreliable proxies for case complexity
- Multiple customer matches require asking for additional identifiers, not heuristic guessing

### Key skills:
- Explicit escalation criteria with few-shot examples in the system prompt
- Execute explicit requests for a human immediately without additional investigation
- Escalate when policy is ambiguous or silent for a specific request
- Ask for additional identifiers when tool results contain multiple matches

**Choose the next action.** Under this support policy, an explicit request for a person triggers handoff immediately, even on the first turn. For dissatisfaction without that request, acknowledge the problem and offer an authorized remedy. If customer records are ambiguous, request a suitable identifier without revealing candidate records. Escalate an unresolved policy gap or exhausted recovery path. Sentiment and self-rated confidence are insufficient on their own.

## 5.3 Implementing Error Propagation Strategies in Multi-agent Systems

**Worked decision.** Two sources succeed and a third times out. Preserve both findings and label the third unknown. If that source is mandatory, defer the affected conclusion until recovery.

### Key knowledge:
- Structured error context (failure type, query, partial results, alternatives) enables smarter coordinator recovery
- Distinguish access failures (timeouts require a retry decision) from valid empty results (no matches)
- Generic error statuses (“search unavailable”) hide valuable context from the coordinator
- Silent suppression or aborting the whole workflow on a single failure are both anti-patterns

### Key skills:
- Return structured error context: failure type, what was attempted, partial results, possible alternatives
- Distinguish access failures from valid empty results
- Recover locally when safe. Report unresolved errors and partial results, including transient failures that have exhausted the retry budget.
- Annotate coverage in synthesis: what is well-supported vs where gaps remain

**Propagate enough to recover.** Report the operation, error type, retries, partial evidence and possible alternatives. A successful empty result can support a limited negative finding. A timeout leaves the evidence unknown. Retry safe reads within a deadline. For an uncertain write, reconcile status before retrying. Surface permission errors without blindly repeating the call.

## 5.4 Managing Context Efficiently When Investigating Large Codebases

**Worked decision.** A long investigation repeats the same file scans. Record paths, revision and verified findings in a scratchpad. After a commit, recheck affected findings before reusing them.

### Key knowledge:
- Context degradation in long sessions: the model starts producing unstable answers and referring to “typical patterns” instead of specific classes
- Scratchpad files preserve key findings across context boundaries
- Delegating to subagents isolates verbose discovery output
- Structured state persistence enables crash recovery

### Key skills:
- Spawn subagents for specific questions while keeping high-level coordination in the main agent
- Use scratchpad files to store key findings and reference them later
- Summarize key findings before spawning next-phase subagents
- Use `/compact` to reduce context usage during long investigations

**Spotting context degradation.** A long session is degrading when the model starts referring to “typical patterns” and generic class names instead of the specific code it was reading. At that point, stop re-deriving: write key findings to a **scratchpad file** and consult it instead of re-running discovery; delegate the verbose reading to a subagent and keep only its one-line summary in the main context; and use `/compact` to reclaim the window. For crash recovery, have each agent export its state to a known location and have the coordinator read a manifest on resume so it knows what is done, in progress, and not started.

## 5.5 Designing Workflows with Human Oversight and Confidence Calibration

**Worked decision.** Overall accuracy is 99% but 8 of 40 handwritten totals are wrong. Route that segment for review, collect more labels and audit a sample of accepted records for drift.

### Key knowledge:
- Aggregate metrics (e.g., 97% overall accuracy) can mask poor performance on specific document types or fields
- Stratified random sampling measures error rates in high-confidence extractions
- Field-level confidence calibration using labeled validation sets
- Validate accuracy by document type and field segment before automating

### Key skills:
- Implement stratified random sampling to detect new error patterns
- Analyze accuracy by document type and field to validate stable performance
- Output field-level confidence scores and calibrate review thresholds using labeled data
- Route low-confidence or ambiguous-source extractions to human review

**Calibrate, then automate.** An aggregate 97% accuracy can hide 40% errors on one document type, so validate **by segment** — by document type and by field — not just overall. Output **field-level** confidence and tune the human-review threshold on labeled validation data; high confidence plus stable per-segment accuracy automates, low confidence or ambiguous sources route to a human. Keep auditing: stratified random sampling of even the high-confidence outputs catches new error patterns before they accumulate.

## 5.6 Preserving Provenance and Handling Uncertainty in Multi-source Synthesis

**Worked decision.** Two reports quote different churn rates. Compare time range and customer definition before combining them. If one counts accounts and the other counts users, report each with its own denominator.

### Key knowledge:
- Attribution is lost during summarization without preserving “claim → source” mappings
- Structured mappings must be preserved during aggregation
- Handle conflicting statistics by annotating conflicts with attribution rather than arbitrarily choosing one value
- Include publication/collection dates to avoid misreading temporal differences as contradictions

### Key skills:
- Require subagents to output “claim → source” mappings (URL, document name, quotes)
- Structure reports to separate stable findings from disputed ones
- Preserve conflicting values with annotations and pass them to the coordinator for reconciliation
- Include publication dates for correct temporal interpretation
- Render content by type: financial data as tables, news as prose, technical findings as structured lists

**Keep the link to evidence.** Attach source ID, location, date and supporting excerpt to each claim. With supported document citations, PDF references can identify pages and plain text references use character offsets. Check that the selected passage supports the claim, including units, population and time period. A citation alone establishes a location.

**Resolve conflicts.** Compare definitions, source authority, populations and collection dates before combining values. A rise from 10% to 15% for comparable cohorts is five percentage points, or 50% relative growth. If the denominator changed, report the figures separately. Preserve attribution and flag any unresolved disagreement.

---

# Wording and decision traps

These are reading checks, not shortcuts. Use them to identify the constraint the item is testing.

| Stem signal | What to do | Common wrong move |
|---|---|---|
| **FIRST / NEXT** | Identify the current lifecycle or diagnostic stage before choosing an action | Choosing a good action that belongs later |
| **BEST / MOST appropriate** | Assume several options may work; rank them against the stated constraint | Picking the most sophisticated or comprehensive option |
| **ROOT CAUSE / underlying issue** | Fix the failing boundary, not the symptom | Adding retries, logging, or review around a structural defect |
| **MUST / guarantee / always** | Look for deterministic enforcement | Relying on prompt wording for an invariant |
| **MINIMIZE cost / latency / risk** | Preserve the required quality/safety bar, then optimize the named axis | Optimizing the wrong axis or degrading the requirement itself |
| **Immediately after a change** | Inspect the changed layer and its dependencies first | Blaming the model before checking retrieval, prompts, config, or permissions |
| **WITHOUT / cannot / prohibited** | Treat it as a hard exclusion | Choosing an otherwise-good option that violates the explicit prohibition |
| **Select N** | Evaluate every option independently against the constraint | Selecting every plausible statement instead of exactly the requested set |
| **Production / enterprise / regulated** | Check ownership, observability, failure handling, least privilege, and evidence | Solving only the happy-path model interaction |
| **Irreversible / high consequence** | Put a human or deterministic control before the action | Reviewing only after the action occurs |

The strongest distractors are usually **reasonable practices applied at the wrong boundary, at the wrong time, or with the wrong strength of guarantee**.

---

# Hands-on labs


## Exercise 1: Multi-tool Agent with Escalation Logic

**Goal:** Design an agent loop with tool integration, structured error handling, and escalation.

**Steps:**
1. Define 3–4 MCP tools with detailed descriptions (include two similar tools to test tool selection)
2. Implement the loop and inject a normal finish, two independent calls, truncation and a denied operation.
3. Add structured error responses: `errorCategory`, `isRetryable`, description
4. Implement an interceptor hook that blocks operations above a threshold and routes to escalation
5. Verify the denied path makes zero changes, each call has one matching result and explicit requests for a human reach the handoff queue.

**Domains:** 1 (Agent architecture), 2 (Tools and MCP), 5 (Context and reliability)

---

## Exercise 2: Configuring Claude Code for Team Development

**Goal:** Configure CLAUDE.md, custom commands, path-specific rules, and MCP servers.

**Steps:**
1. Create a project-level CLAUDE.md with universal standards
2. Create `.claude/rules/` files with YAML frontmatter for different code areas (`paths: ["src/api/**/*"]`, `paths: ["**/*.test.*"]`)
3. Create a project skill under `.claude/skills/` with `context: fork` and `allowed-tools`
4. Configure a shared MCP server using environment references. Add a private local server for one project and verify its visibility in a second project.
5. Test planning mode vs direct execution on tasks of different complexity

**Domains:** 3 (Claude Code configuration), 2 (Tools and MCP)

---

## Exercise 3: Structured Data Extraction Pipeline

**Goal:** JSON schemas, `tool_use` for structured output, validation/retry loops, batch processing.

**Steps:**
1. Define an extraction tool with a JSON schema (required/optional fields, enums with "other", nullable fields)
2. Build a validation loop: on error, retry with the document, the incorrect extraction, and the specific validation error
3. Add few-shot examples for documents with different structures
4. Use batch processing via the Message Batches API: 100 documents, handle failures via `custom_id`
5. Inject one invalid total, one absent field and one expired request. Check that valid records are preserved, missing evidence is flagged and only eligible failures are retried.

**Domains:** 4 (Prompt engineering), 5 (Context and reliability)

---

## Exercise 4: Designing and Debugging a Multi-agent Research Pipeline

**Goal:** Subagent orchestration, context passing, error propagation, synthesis with source tracking.

**Steps:**
1. A coordinator with 2+ subagents (`allowedTools` includes `"Agent"` when delegation should be auto-approved; context is passed explicitly in prompts)
2. Run independent subagents concurrently and keep each prompt self-contained
3. Require structured subagent output: claim, quote, source URL, publication date
4. Simulate a subagent timeout: return structured error context to the coordinator and continue with partial results
5. Inject conflicting data and a timeout. Confirm the report links both values to sources and labels the timed-out source as unavailable.

**Domains:** 1 (Agent architecture), 2 (Tools and MCP), 5 (Context and reliability)

---

# Out-of-Scope Topics

The following adjacent topics will **NOT** be on the exam:

- Fine-tuning Claude models or training custom models
- Claude API authentication, billing, or account management
- Detailed implementation in specific programming languages or frameworks (beyond what’s needed for tool/schema configuration)
- Deploying or hosting MCP servers (infrastructure, networking, container orchestration)
- Claude’s internal architecture, training process, or model weights
- Constitutional AI, RLHF, or safety training methodologies
- Embedding models or vector database implementation details
- Computer use (browser automation, desktop interaction)
- Image analysis capabilities (Vision)
- Streaming API or server-sent events
- Rate limiting, quotas, or detailed API cost calculations
- OAuth, API key rotation, or authentication protocol details
- Cloud-provider-specific configurations (AWS, GCP, Azure)
- Performance benchmarks or model comparison metrics
- Prompt caching implementation details (beyond knowing it exists)
- Token counting algorithms or tokenization specifics

---

# Learning loop

Use the dashboard sequence instead of reading the entire guide repeatedly:

1. **Diagnose** — use a weighted drill or domain drill to find a specific task statement that fails.
2. **Study** — return to that task statement in this guide and inspect the decision rule and examples.
3. **Explain** — state why the correct approach fits the constraint and why the nearest alternative fails.
4. **Apply** — complete the corresponding hands-on exercise or a new scenario question.
5. **Retrieve later** — re-test after a delay rather than immediately re-reading.
6. **Interleave** — once individual domains are stable, mix domains so the problem itself must cue the right strategy.
7. **Master** — proceed to full mocks only after repeated errors have stopped recurring.

A practice score is a training signal. Readiness depends on stable performance across task statements, the ability to explain trade-offs, and successful completion of the hands-on work.
