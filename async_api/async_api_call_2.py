
import asyncio
import httpx

url = "https://jsonplaceholder.typicode.com/users"


async def get_user_details_by_id(
    client: httpx.AsyncClient,
    user_id: int
) -> dict:

    response = await client.get(f"{url}/{user_id}")

    response.raise_for_status()

    return {
        "id": user_id,
        "details": response.json()
    }


async def main() -> None:

    async with httpx.AsyncClient(timeout=10) as client:

        result = await asyncio.gather(
            get_user_details_by_id(client, 1),
            get_user_details_by_id(client, 2),
            get_user_details_by_id(client, 3)
        )

        print(result)


if __name__ == "__main__":
    asyncio.run(main())



