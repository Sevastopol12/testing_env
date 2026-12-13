from collections.abs import abc
import asyncio

async def temp():
    def test_df():
        return "A"
    return await asyncio.to_thread(test_df)


asyncio.run(temp())