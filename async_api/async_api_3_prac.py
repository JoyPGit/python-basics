import asyncio
from asyncio import Future
from types import CoroutineType
from typing import Any

import httpx
from httpx import Response

import requests
from cli.cmdoptions import retries

"""
It must fetch three independent resources concurrently:
1. Customer profile: fetch_customer(user_id)
2. Recent orders: fetch_orders(user_id)
3. Recommendations: fetch_recommendations(user_id)
"""


# but gather needs coroutines?
async def fetch_customer_profile(user_id: str) -> dict:
    result = requests.get(f"http://127.0.0.1:8000/fetch/customer/{user_id}")
    return {"customer_profile": result.json()}


async def fetch_orders(user_id: str) -> dict:
    result = requests.get(f"http://127.0.0.1:8000/fetch/order/{user_id}")
    return {"orders": result.json()}


async def fetch_recommendations(user_id: str) -> dict:
    result = requests.get(f"http://127.0.0.1:8000/fetch/recommendations/{user_id}")
    return {"recommendations": result.json()}


# future
async def get_customer_dashboard(user_id: str) -> Future[tuple[dict[Any, Any], dict[Any, Any], dict[Any, Any]]]:
    # requests.get(f"http://127.0.0.1:8000/fetch/customer/{user_id}")
    # requests.get(f"http://127.0.0.1:8000/fetch/order/{user_id}")
    # requests.get(f"http://127.0.0.1:8000/fetch/recommendations/{user_id}")
    return asyncio.gather(fetch_customer_profile(user_id), fetch_orders(user_id), fetch_recommendations(user_id))


# need to use gather()
asyncio.gather(get_customer_dashboard())

"""
HTTP implementation	 Blocking
Timeout handling	 Missing
Partial failure	     Missing
Return typing	     Incorrect
"""

"""
use httpx
3 methods are fine
it needs its own client -> AsyncClient()
"""

BASE_URL = "http://127.0.0.1:8000/fetch"


async def fetch_customer_profile(client: Any, user_id: str) -> dict:
    result = client.get(f"{BASE_URL}/customer/{user_id}")
    return {"customer_profile": result.json()}


async def fetch_orders(client: Any, user_id: str) -> dict:
    result = client.get(f"{BASE_URL}/order/{user_id}")
    return {"orders": result.json()}


async def fetch_recommendations(client: Any, user_id: str) -> dict:
    result = client.get(f"{BASE_URL}/recommendations/{user_id}")
    return {"recommendations": result.json()}


# step 1 add httpx,  return_exceptions=True
# With return_exceptions=True, exceptions are returned alongside successful results,
# allowing partial success.
async def get_customer_dashboard(client: httpx.AsyncClient, user_id: str) -> Future[dict[Any, Any]]:
    with httpx.AsyncClient() as client:
        results = asyncio.gather(fetch_customer_profile(client, user_id),
                                 fetch_orders(client, user_id),
                                 fetch_recommendations(client, user_id),
                                 return_exceptions=True)

        keys = {}


# step 2 with timeout
async def fetch_customer_profile(client: httpx.AsyncClient, user_id: str) -> CoroutineType[Any, Any, Response]:
    async with asyncio.timeout(2):
        result = client.get(f"{BASE_URL}/customer/{user_id}")
        return result


# step 3 await get call

# step 4 response.raise_for_status()
async def fetch_customer_profile(client: httpx.AsyncClient, user_id: str) -> CoroutineType[Any, Any, Response]:
    async with asyncio.timeout(2):
        result = await client.get(f"{BASE_URL}/customer/{user_id}")
        result.raise_for_status()
        return result

# step 5 error handling, check with isinstance, await missing on gather
async def get_customer_dashboard(client: httpx.AsyncClient, user_id: str) -> Future[dict[Any, Any]]:
    with httpx.AsyncClient() as client:
        result = await asyncio.gather(fetch_customer_profile(client, user_id),
                                 fetch_orders(client, user_id),
                                 fetch_recommendations(client, user_id),
                                 return_exceptions=True)

        keys = ["customer", "orders", "recommendations"]
        response = {}
        errors = {}
        for key, value in zip(keys, result):
            if isinstance(value, asyncio.CancelledError):
                raise result

            if isinstance(value, BaseException):
                errors[key] = (
                    "Request timed out"
                    if isinstance(result, TimeoutError)
                    else str(result)
                )
            else:
                response[key] = result
    response["errors"] = errors

"""
zip() function is used to pair elements from multiple iterables (like lists or tuples) together based on their positions, returning a single iterator of tuples
"""

"""
# Successful result
{"customer": "John"}

# Failed result with return_exceptions=True
TimeoutError("Request timed out")


[
    {"name": "John"},
    TimeoutError("Request timed out"),
    [{"product": "Laptop"}]
]
"""