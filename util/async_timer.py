import functools
import time
from typing import Callable, Any

def async_timed():
    def wrapper(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapped(*args, **kwargs):
            print(f'starting {func} with args {args} kwargs {kwargs}')
            start = time.time()
            try:
                return await func(*args, **kwargs)
            finally:
                end = time.time()
                total = end - start
                print(f'total: {total} s')

        return wrapped
    return wrapper

import asyncio

@async_timed()
async def delay(delay_seconds: int):
    print(f'sleeping for {delay_seconds}')
    await asyncio.sleep(delay_seconds)
    print(f'finished in delay seconds')
    return delay_seconds

@async_timed()
async def main():
    task_one = asyncio.create_task(delay(2))
    task_two = asyncio.create_task(delay(3))

    await task_one
    await task_two

asyncio.run(main())