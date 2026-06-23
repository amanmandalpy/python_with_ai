import asyncio

import time


async def fetch_data(task_name, delay):
    print(f"Task {task_name}: Started. Waiting for {delay} seconds...")


    await asyncio.sleep(delay)

    print(f"Task {task_name}: Finished!")

    return f"Data from {task_name}"
async def main():
    start_time = time.time()

    print("--- Running Tasks concurrently--")

    results = await asyncio.gather(
        fetch_data("Database", 2),
        fetch_data("OpenAI API", 3),
        fetch_data("Email service", 1)
    )

    end_time = time.time()

    print("\n ----All result---")

    print(results)

    print(f"Total time taken: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())