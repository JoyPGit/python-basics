import asyncio
import httpx

semaphore = asyncio.Semaphore(10)

url = "http://127.0.0.1:8000"

# semaphore goes in the api call method
async def call_api(client:httpx.AsyncClient, user_id: str):
    # integrate with httpx
    response = await client.get(f"url/{user_id}")
    response.raise_for_status()
    return response

async def main():
    # create a list of 100 tasks
    # pass all to gather
    async with httpx.AsyncClient() as client:
        tasks = [
            call_api(client, str(i))
            for i in range(100)
        ]

        results = await asyncio.gather(*tasks)


asyncio.run(main())



# semaphore goes in the api call method
async def call_api(client:httpx.AsyncClient, user_id: str):
    # integrate with httpx
    async with semaphore:
        response = await client.get(f"url/{user_id}")
        response.raise_for_status()
        return response


"""
to integrate multiple async with calls
use nested
 
async with asyncio.timeout(5):
    async with semaphore:
        response = await client.get(url)
        
        
The five-second timeout covers both:
1. Waiting to acquire the semaphore.
2. Executing the HTTP request.
"""