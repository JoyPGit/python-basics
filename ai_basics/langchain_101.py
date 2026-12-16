import random
from dataclasses import dataclass

from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer
from openai.types.conversations import conversation

from dotenv import load_dotenv

load_dotenv()
from langchain_core.tools import tool

import requests
from langchain.agents import create_agent

from starlette.responses import Response

# https://www.langchain.com/blog/deep-agents-vs-langchain-vs-langgraph

"""
LangChain 1.0 -> everything under one package
library for agents
uv add "langchain[openai]"
"""

model = init_chat_model(
    model="gpt-4.1-mini",
    temperature=0.4
)

conversation = [
    SystemMessage('You are a helpful assistant for question regarding programming'),
    HumanMessage("What is LangGraph"),
    AIMessage("Python is an interpreted programming language"),
    HumanMessage("When was it launched"),
]

# simple_llm_response = model.invoke(conversation)
# print(f"simple llm response {simple_llm_response}")

################################################################

@tool('look_up_user_city', description="Look up user's city")
def look_up_user_city():
    if random.randint(1, 4232) %2 == 0:
        return "bangalore"
    else:
        return "bhubaneswar"

# Removed return_direct=True from get_weather: When return_direct=True is set, the agent stops immediately after get_weather runs—skipping both your humorous system_prompt and your WeatherResponse structured formatting.
@tool('get_weather', description="return weather info for a given city"
    # , return_direct=True
      )
def get_weather(city: str) -> Response:
    response = requests.get(f"https://wttr.in/{city}?format=j1")
    # print(response.json())
    return response.json()

# 1. Define the Context schema
@dataclass
class Context:
    user_id: str

@dataclass
class WeatherResponse:
    summary: str
    city: str
    humidity: float
    temperature: float

# single tool
# agent = create_agent(
#     model="gpt-4.1-mini",  # OPEN_AI_KEY
#     tools=[get_weather],
#     system_prompt="You are a helpful weather assistant, who always cracks jokes and is both humorous and helpful"
# )

# # agent calling LLM
# response = agent.invoke({
#     "messages": [
#         {"role": "user", "content": "What is the weather in Bangalore"}
#     ]
# })
# print(response[-1])

# Allowlist your custom dataclass (or pass allowed_msgpack_modules=True in dev to allow all)
serde = JsonPlusSerializer(allowed_msgpack_modules=[("__main__", "WeatherResponse")])
checkpointer = InMemorySaver(serde = serde)

agent = create_agent(
    model = model,
    tools = [get_weather, look_up_user_city],
    system_prompt="You are a helpful weather assistant, who always cracks jokes and is both humorous and helpful",
    context_schema=Context,
    response_format=WeatherResponse,
    checkpointer = checkpointer

)



# 3. Pass the Context instance at invocation time
# context is needed for memory
# need to pass thread id in context
result = agent.invoke(
    {"messages": [{"role": "user", "content": "What is the weather in my city?"}]},
    context=Context(user_id="user_1"),
    config={"configurable": {"thread_id": "thread-1"}}
)

print(result["structured_response"])



# FOLLOW UP
result = agent.invoke(
    {"messages": [{"role": "user", "content": "Is this usual weather?"}]},
    context=Context(user_id="user_1"),
    config={"configurable": {"thread_id": "thread-1"}}
)

print(result["structured_response"])