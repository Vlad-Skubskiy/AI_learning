import asyncio

async def delay(delay_seconds: int):
    print(f"sleeping for {delay_seconds} s")
    await asyncio.sleep(delay_seconds)
    print(f"finished sleeping for {delay_seconds}s")
    return delay_seconds
