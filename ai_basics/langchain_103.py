import time
from typing import Any

from langchain.agents.middleware.types import StateT, AgentState
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.runtime import Runtime
from langgraph.typing import ContextT

from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.agents.middleware import dynamic_prompt, ModelRequest, AgentMiddleware
from pydantic.dataclasses import dataclass


@dataclass
class Context:
    user_role: str


# learn middlewares, ModelRequest
@dynamic_prompt
def user_role_prompt(request: ModelRequest) -> str:
    user_role = request.runtime.context.user_role
    base_prompt = "You are a helpful assistant who replies concisely"
    match user_role:
        case 'expert':
            return f"{base_prompt} Provide detailed technical response"
        case 'amateur':
            return f"{base_prompt} Keep response simple and basic"
        case 'child':
            return f"{base_prompt} Explain as if explaining to a 10 yr old"
        case _:
            return base_prompt


agent = create_agent(
    model="gpt-4.1-mini",
    middleware=[user_role_prompt],
    context_schema=Context
)

# Pass context=Context(user_role="expert") (or "amateur", "child") to invoke:
# It should be a list of message dicts directly:
# response = agent.invoke(
#     {
#         'messages': [
#             {
#                 "role": "user",
#                 "content": "Explain LangGraph"
#             }
#         ]
#     },
#     context=Context(user_role="expert")
# )
#
# print(response["messages"][-1].content)


class HooksDemo(AgentMiddleware):

    def __init__(self):
        super().__init__() # why super()
        self.start_time = 0.0

    def before_model(self, state: AgentState, runtime: Runtime[ContextT]) -> dict[str, Any] | None:
        self.start_time = time.time()
        print("before model", self.start_time)

    def before_agent(self, state: AgentState, runtime: Runtime[ContextT]) -> dict[str, Any] | None:
        print("before agent", self.start_time)

    def after_model(self, state: AgentState, runtime: Runtime[ContextT]) -> dict[str, Any] | None:
        print("after model", self.start_time)

    def after_agent(
        self, state: AgentState, runtime: Runtime[ContextT]
    ) -> dict[str, Any] | None:
        print("after agent", self.start_time)


agent = create_agent("gpt-4.1-mini", middleware=[HooksDemo()])
response = agent.invoke(
    {
        "messages": [
            SystemMessage("You are a helpful assistant who replies concisely"),
            HumanMessage("What are middlewares in langchain")
        ]
    }
)


print(response["messages"][-1].content)