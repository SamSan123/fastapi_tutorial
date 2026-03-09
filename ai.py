import asyncio
import time

async def demo():
    print("Start")
    await asyncio.sleep(2)
    print("End")

start = time.time()
asyncio.run(demo())
print("Time:", time.time() - start)



import asyncio
import random

async def fetch(url):
    delay = random.uniform(0.5, 2)
    await asyncio.sleep(delay)
    return f"Data from {url} ({delay:.2f}s)"

async def main():
    urls = ["google.com"]
    results = await asyncio.gather(*(fetch(u) for u in urls))
    for r in results:
        print(r)

asyncio.run(main())
