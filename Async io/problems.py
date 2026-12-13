import asyncio
import time
import threading
from concurrent.futures import ThreadPoolExecutor

async def task_complete(name,delay):
    print(f"[{name}] started")
    await asyncio.sleep(delay)
    print(f"[{name}] finished after {delay}s")
    return name
async def task_demo():
    task1 = asyncio.create_task(task_complete("task1", 3))
    task2 = asyncio.create_task(task_complete("task2", 1))
    r1=await task1
    r2=await task2
    print("Task results: ", r1, r2)
asyncio.run(task_demo())

async def task_complete(name,delay):
    print(f"[{name}] started")
    await asyncio.sleep(delay)
    print(f"[{name}] finished after {delay}s")
    return name
async def task_demo():
    task1 = asyncio.create_task(task_complete("task1", 3))
    task2 = asyncio.create_task(task_complete("task2", 1))
    for task in asyncio.as_completed([task1,task2]):
        res=await task
        print("Completed task:", res)
asyncio.run(task_demo())