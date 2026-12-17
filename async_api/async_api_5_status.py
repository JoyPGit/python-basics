import asyncio
from asyncio import CancelledError
from typing import Any

import httpx
from httpcore import TimeoutException

from exceptions import NetworkConnectionError
from network.utils import raise_for_status

semaphore = asyncio.Semaphore(10)

"""
Semaphore released automatically before retry — correct, because the async with semaphore block exits when an exception propagates.

HTTPX network timeouts raise httpx.TimeoutException, while your outer asyncio.timeout() raises built-in TimeoutError. Handle both

"""

"""
throw an exception using raise
explicitly re-raise errors that aren't retryable.
"""


async def call_api(client: Any, user_id: str, base_delay=0.5, max_attempts=4):
    delay = 0
    for i in range(4):
        try:
            async with asyncio.timeout(5):
                async with semaphore:
                    response = await client.get(f"/users/{user_id}")
                    response.raise_for_status()
                    return response.json()
        except httpx.HTTPStatusError as exc:
            # Fail-fast on unknown 4xx errors
            if exc.response.status_code == 404:
                raise ValueError(f"User {user_id} not found") from exc
            if exc.response.status_code == 400:
                raise ValueError(f"BAD request: User {user_id} not found") from exc
            if exc.response.status_code == 500:
                await asyncio.sleep(base_delay, i)
            if exc.response.status_code == 403:
                raise ValueError(f"Forbidden: User {user_id} not found") from exc
        except (TimeoutException, TimeoutError, httpx.NetworkError):
            # swallow on previous attempts, loop takes care
            # Re-raise on our last attempt (never swallow it)
            if i == max_attempts - 1:
                raise

        # Only reached if a retryable error occurred and attempts remain
        await asyncio.sleep(backoff(base_delay, i))


def backoff(delay: float, attempt: int):
    return delay * (2 ** attempt)


async def main():
    async with httpx.AsyncClient() as client:
        result = await call_api(client, "1")


# backoff needn't be async
# don't forget await
# dont swallow exception does ignoring it swallow it?


### concise
async def call_api(
        client: httpx.AsyncClient,
        user_id: str,
        base_delay: float = 1,
        max_attempts: int = 3
):
    last_error = None

    for attempt in range(max_attempts):

        try:
            async with asyncio.timeout(5):
                async with semaphore:
                    response = await client.get(
                        f"/users/{user_id}"
                    )
                    response.raise_for_status()
                    return response.json()

        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            if status != 429 and not (500 <= status <= 599):
                raise

            last_error = exc
        except (TimeoutError, httpx.TimeoutException) as exc:
            last_error = exc

        if attempt < max_attempts - 1:
            await asyncio.sleep(backoff(base_delay, attempt))

    raise last_error
