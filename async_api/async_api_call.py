import asyncio

import httpx

import requests
from watchfiles import awatch

url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url)

# print(response.status_code)
# print(response.json())


async def get_user_details_by_id(user_id: int) -> dict:
    response = requests.get(f"{url}/{user_id}")
    return {"id" : user_id, "details" : response.json()}


async def get_user_details_by_id_async(client: httpx.AsyncClient, user_id: int) -> dict:
    response = await client.get(f"{url}/{user_id}")
    return {"id" : user_id, "details" : response.json()}


async def main() -> None:
    # asyncio.get_event_loop().run_until_complete(get_user_details_by_id(1))
    # for id in range(1, 4):
    #     result = await get_user_details_by_id(id)
    #     print(result)
    result = await asyncio.gather(get_user_details_by_id(1), get_user_details_by_id(2))
    result_async = await asyncio.gather(get_user_details_by_id_async(1), get_user_details_by_id(2))
    print(result)
    print(result_async)

# why dunder main
# if class is run, __name__ var is assigned value main
if __name__ == "__main__":
    asyncio.run(main())

## POST Call
payload = {
    "title": "Python",
    "body": "Learning API calls",
    "userId": 1
}

response = requests.post(
    url,
    json=payload,
    timeout=10
)

print(response.status_code)
print(response.json())



# how to extract value from await
# be careful with async functions, assigning them doesn't invoke them
# call them using await

"""
if i want to run main, i won't be able to use await as it's not inside a method?
Yes, 3 ways to overcome
- Use asyncio.run() [preferred]
- Use an existing event loop
      loop = asyncio.get_event_loop()
      loop.run_until_complete(main())
"""

# asyncio.run(main()) internal working
# Conceptually, asyncio.run() performs these operations:
#
# Creates a new event loop.
# Schedules the main() coroutine to execute.
# Runs the event loop until main() completes.
# Returns the result of main(), if any.
# Cleans up asynchronous generators and shuts down the executor.
# Closes the event loop.

# asyncio.get_event_loop().run_until_complete(get_user_details_by_id(1)) internal working


# Your get_user_details_by_id() function is asynchronous in declaration, but the HTTP request inside it is synchronous.
# requests.get() blocks the thread. Therefore, even though you're using asyncio.gather(),
# your API calls aren't genuinely running concurrently.



# what are asynchronous generators



"""
`await task1()`
You are saying:
- Execute task1.
- Wait until task1 completes.
- Then continue executing main.
"""