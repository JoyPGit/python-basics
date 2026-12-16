"""
Implement call_api() with these requirements:
1. Use HTTPX AsyncClient.
2. Use asyncio.Semaphore(10).
3. Maximum 3 attempts (including the initial request).
4. Retry HTTP 429 and 5xx errors.
5. Retry network and operation timeouts.
6. Don't retry HTTP 400, 401, 403 or 404.
7. Exponential backoff: 1 second, then 2 seconds.
8. Release the semaphore before sleeping.
9. Never swallow CancelledError.
10. Propagate the final failure after exhausting retries.
"""

import httpx
import asyncio

semaphore = asyncio.Semaphore(10)


# use await with async
async def call_api(client, user_id: str, max_attempts: int = 3):
    async with asyncio.timeout(5):
        final_error = None
        for attempt in range(max_attempts):
            try:
                async with semaphore:
                    response = await client.get(f"/users/{user_id}")
                    response.raise_for_status()
                    return response.json()

            except httpx.HTTPStatusError as exc:
                status = exc.response.status_code
                if status != 429 and not (500 <= status <= 599):
                    if attempt == max_attempts - 1:
                        final_error = exc
                else:
                    raise
            except asyncio.TimeoutError:
                raise asyncio.TimeoutError
            except Exception:
                raise Exception("Unexpected error")

            # sleep if swallowed timeout and any other error
            await asyncio.sleep(2 ** attempt)
        raise final_error


# missing backoff

async def main():
    async with httpx.AsyncClient() as client:
        await call_api(client, 1)


"""
Semaphore scope is wrong. It's acquired before the retry loop, so it's held during every retry and backoff. Move it inside the try, around each individual HTTP request.

2. You never call raise_for_status(). Without it, HTTP 429/500 responses won't raise HTTPStatusError.

3. HTTP status logic is reversed. For non-retryable errors, raise immediately. For retryable errors, save the exception and retry if attempts remain.

4. Timeout handling is incomplete. Catch TimeoutError and httpx.TimeoutException. Your outer timeout currently covers the entire operation, including retries.

5. Network errors aren't handled. Include the appropriate HTTPX network exception.

6. No backoff. Sleep for 1 second after attempt 1, then 2 seconds after attempt 2.

7. Don't replace exceptions. raise Exception("Unexpected error") loses the original failure context.

"""

import asyncio
import httpx

semaphore = asyncio.Semaphore(10)


async def call_api(client: httpx.AsyncClient, user_id: str, max_attempts: int = 3):
    final_error: Exception | None = None

    for attempt in range(max_attempts):
        try:
            # Req 4 & 5: Per-attempt operation timeout (not wrapping the whole retry loop)
            async with asyncio.timeout(5):
                # Req 2 & 8: Acquire semaphore only for the active HTTP call;
                # exiting this block releases it before any backoff sleep.
                async with semaphore:
                    response = await client.get(f"/users/{user_id}")
                    response.raise_for_status()
                    return response.json()

        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            # Req 4 & 6: Retry only 429 and 5xx; raise 400, 401, 403, 404 immediately
            if status == 429 or (500 <= status <= 599):
                final_error = exc
            else:
                raise

        except (TimeoutError, httpx.TimeoutException, httpx.NetworkError) as exc:
            # Req 5: Catch operation timeouts, HTTPX timeouts, and network errors
            final_error = exc

        # Note on Req 9 & 7 (Feedback):
        # - CancelledError is a BaseException and isn't caught here, so it propagates naturally.
        # - Any other unexpected exception propagates directly without being wrapped/replaced.

        # Req 3 & 7: Sleep 1s after attempt 0, 2s after attempt 1; don't sleep after the final attempt
        if attempt < max_attempts - 1:
            await asyncio.sleep(2 ** attempt)

    # Req 10: Propagate the final failure after exhausting all attempts
    raise final_error


async def main():
    async with httpx.AsyncClient(base_url="http://127.0.0.1:8000") as client:
        # Pass user_id as a string to match the type hint
        await call_api(client, "1")


"""
Concurrency control and retry scheduling should be separate.
You don't want failed requests sleeping while occupying scarce concurrency slots.

move the api call to a separate method
"""
# Layer 1: Concurrency-controlled single attempt
async def _fetch_user(client: httpx.AsyncClient, user_id: str) -> dict:
    async with asyncio.timeout(5):
        async with semaphore:
            response = await client.get(f"/users/{user_id}")
            response.raise_for_status()
            return response.json()


# Layer 2: Retry & backoff scheduler (holds zero semaphore slots while sleeping)
async def call_api(
    client: httpx.AsyncClient, user_id: str, max_attempts: int = 3
) -> dict:
    final_error: Exception | None = None

    for attempt in range(max_attempts):
        try:
            return await _fetch_user(client, user_id)

        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            if status == 429 or (500 <= status <= 599):
                final_error = exc
            else:
                raise

        except (TimeoutError, httpx.TimeoutException, httpx.NetworkError) as exc:
            final_error = exc

        if attempt < max_attempts - 1:
            await asyncio.sleep(2 ** attempt)

    assert final_error is not None
    raise final_error
