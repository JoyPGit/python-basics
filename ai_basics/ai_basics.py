import asyncio
from collections.abc import AsyncIterator
from pydantic import BaseModel, Field, ValidationError


# 1. Strict schema for structured LLM / tool outputs
class ToolDecision(BaseModel):
    tool_name: str = Field(min_length=1)
    confidence: float = Field(ge=0.0, le=1.0)
    arguments: dict[str, str] = Field(default_factory=dict)


# 2. Async generator simulating streamed tokens
async def stream_response(prompt: str) -> AsyncIterator[str]:
    words = ["Analyzing", "request:", prompt[:30], "...", "Done."]
    for word in words:
        await asyncio.sleep(0.05)
        yield word + " "


# 3. Concurrent I/O simulation with asyncio.gather
async def call_model(model_name: str, query: str) -> str:
    await asyncio.sleep(0.1)
    return f"[{model_name}] answered '{query}'"

# Indicates the function modifies the app in place and does not return a value.

async def main() -> None:
    raw_llm_json = '{"tool_name": "search_docs", "confidence": 0.92, "arguments": {"q": "uv sync"}}'
    decision = ToolDecision.model_validate_json(raw_llm_json)
    print("Validated decision:", decision)

    try:
        ToolDecision.model_validate_json('{"tool_name": "", "confidence": 1.5}')
    except ValidationError as exc:
        print("Caught invalid output cleanly:", exc.error_count(), "errors")

    results = await asyncio.gather(
        call_model("fast-model", "routing"),
        call_model("reasoning-model", "planning"),
    )
    print("Concurrent results:", results)

    print("Streamed output: ", end="")
    async for chunk in stream_response("Explain Python async generators for AI"):
        print(chunk, end="", flush=True)
    print()


if __name__ == "__main__":
    asyncio.run(main())