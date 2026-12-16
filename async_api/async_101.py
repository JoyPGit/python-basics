import asyncio
from typing import Any

# coroutine
async def fetch_data(delay, id) -> dict[str, Any]:
    print(f"fetch_data", {id})
    await asyncio.sleep(delay) # why await?
    print(f"fetching done, {id}")
    return {"id": id}

# main coroutine
async def main():
    task1 = fetch_data(1, 1)
    await task1
    task2 = fetch_data(2, 2)
    await task2
    print("start of coroutine via tasks")
    # tasks -> schedule a coroutine to run as soon as possible, run multiple simultaneously
    # schedules the coroutine to run on the event loop.
    # It doesn't wait for the coroutine to finish.
    task1 = asyncio.create_task(fetch_data(delay=1, id=1))
    task2 = asyncio.create_task(fetch_data(delay=2, id=2))

    # check all the tasks currently queued
    tasks = asyncio.all_tasks()
    for task in tasks:
        print(f"Name: {task.get_name()} | Done: {task.done()} | Coro: {task.get_coro()}")
              # f" | Stack : {task.get_stack()}")

    await task1
    await task2
    # why late but why event loop isn't picking it up once task1 and task2 go to sleep ?
    """
    The task must be created (scheduled) before you expect the event loop to execute it
    concurrently with other tasks. As task 2 is already created it is picked up
    """


    task3 = asyncio.create_task(fetch_data(delay=3, id=3))
    await task3
    print("end of coroutine via tasks", task1.result(), task2.result())

    print("start of coroutine via gather", task1.result(), task2.result())
    results = await asyncio.gather(task1, task2, task3)
    # won't stop others if one fails

    print("start of coroutine via task group", task1.result(), task2.result())
    tasks = []
    # task group can handle errors, stops all if one fails
    # async with -> async context manager
    async with asyncio.TaskGroup() as g:
        for i in range(4):
            task = g.create_task(fetch_data(delay=i, id=i))
            tasks.append(task)

    # print(tasks)
    print("end of main coroutine")

"""
with is a context manager statement that sets up a resource before a block runs and automatically cleans it up when the block exits
    
with open("notes.txt", "r") as f:
    content = f.read()

"""

# print(type(main)) # <class 'function'>
# print(main()) # <coroutine object main at 0x106a8a2f0>

# main() # coroutine 'main' was never awaited
asyncio.run(main()) # event loop new? NO



# a method defined with async returns a coroutine object
# coroutine object needs to be awaited for it to be actually executed
# await can only be used inside an async method


# task = asyncio.create_task(main()) vs await main()
# results = await asyncio.gather(task1, task2, task3)
# vs results = asyncio.gather(task1, task2, task3)