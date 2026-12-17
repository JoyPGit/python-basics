# LangChain Middleware Quick-Reference Notes

## 1. Core Concept
Middleware lets you intercept, transform, and control agent execution inside `create_agent(...)` without altering the core ReAct loop (`model call -> tool calls -> repeat -> stop`).

* **Attachment:** Pass an ordered list via `create_agent(model=..., tools=..., middleware=[...])`.
* **LangGraph Compatibility:** Because `create_agent` compiles to a LangGraph `StateGraph`, all attached middleware (HITL interrupts, retries, summarization, PII redaction) travels with the agent when embedded as a subgraph node.

---

## 2. Hook Types: Node-Style vs. Wrap-Style

| Hook | Style | When It Runs | Primary Use Cases |
| :--- | :--- | :--- | :--- |
| `before_agent` / `abefore_agent` | Node | Once at start of `invoke` / `stream` | Load user context/memory, validate initial input |
| `before_model` / `abefore_model` | Node | Before every LLM call in the loop | Trim/summarize messages, inspect state, enforce call budgets |
| `wrap_model_call` / `awrap_model_call` | Wrap | Around each LLM call (`request, handler`) | Dynamic prompts/models/tools, retries, fallbacks, caching, short-circuiting |
| `wrap_tool_call` / `awrap_tool_call` | Wrap | Around each tool call (`request, handler`) | Tool retries, error formatting, logging, input/output mutation |
| `after_model` / `aafter_model` | Node | After every LLM response | Output guardrails, refusal detection, conditional jumps/routing |
| `after_agent` / `aafter_agent` | Node | Once when agent loop finishes | Persist final state, flush traces/metrics, cleanup |

---

## 3. Execution & Composition Order
Given `middleware=[m1, m2, m3]`:

* **`before_*` hooks:** Run **first-to-last** (`m1 -> m2 -> m3`).
* **`after_*` hooks:** Run **last-to-first** (`m3 -> m2 -> m1`).
* **`wrap_*` hooks:** Nest like onion layers—**first middleware is outermost** (`m1 -> m2 -> m3 -> target -> m3 -> m2 -> m1`).

---

## 4. Modifying State & Runtime Context
* **Reading Runtime Context:** Access typed runtime config passed to `agent.invoke(..., context=...)` via `request.runtime.context` (requires `context_schema=...` on `create_agent`).
* **Updating Agent State:**
  * **Node-style hooks (`before_*`, `after_*`):** Return a `dict` directly; LangGraph applies it using the state schema's reducers.
  * **Wrap-style hooks (`wrap_model_call`):** Return `ExtendedModelResponse(..., command=Command(update={...}))` to attach state updates alongside the `ModelResponse`.
  * **Wrap-style hooks (`wrap_tool_call`):** Return a `ToolMessage` or a `Command` directly.

---

## 5. Prebuilt Middleware (`langchain.agents.middleware`)

| Middleware | Purpose |
| :--- | :--- |
| `SummarizationMiddleware` | Compresses older conversation history when token/message thresholds are hit |
| `HumanInTheLoopMiddleware` | Pauses execution via LangGraph interrupts for `approve` / `edit` / `reject` on specified tools |
| `PIIMiddleware` | Detects and redacts/masks sensitive data (emails, cards, etc.) in messages |
| `ModelFallbackMiddleware` | Falls back across backup models in sequence if the primary model fails |
| `ModelRetryMiddleware` / `ToolRetryMiddleware` | Retries transient model or tool exceptions with exponential backoff and jitter |
| `ModelRefusalMiddleware` | Raises `ModelRefusalError` when a provider returns a safety refusal instead of treating it as normal completion |
| `ModelCallLimitMiddleware` / `ToolCallLimitMiddleware` | Caps total model or tool invocations per run to prevent runaway loops |
| `LLMToolSelectorMiddleware` | Uses an LLM step to filter large toolsets down to relevant tools before the main call |
| `ContextEditingMiddleware` | Prunes stale tool outputs (e.g., `ClearToolUsesEdit`) when context grows large |

---

## 6. Custom Middleware Patterns

### A. Decorator Style (Single Hook)
Best for lightweight, single-purpose logic (`@dynamic_prompt`, `@before_model`, `@after_model`, `@wrap_model_call`, `@wrap_tool_call`):

```python
from typing import Callable
from langchain.agents.middleware import (
    ModelRequest,
    ModelResponse,
    dynamic_prompt,
    wrap_model_call,
)


@dynamic_prompt
def role_based_prompt(request: ModelRequest) -> str:
    role = request.runtime.context.user_role
    return f"You are a concise assistant speaking to a {role}."


@wrap_model_call
def log_model_latency(
    request: ModelRequest,
    handler: Callable[[ModelRequest], ModelResponse],
) -> ModelResponse:
    response = handler(request)  # Call 0x to short-circuit, >1x to retry
    return response