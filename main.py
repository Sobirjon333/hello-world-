import asyncio, time
async def timer(name, sec):
    await asyncio.sleep(sec)
    print(f"{name} ready")

async def sequen_timers():
    start = time.perf_counter()
    await timer ("timer 1", 1)
    await timer ("timer 2", 2)
    await timer ("timer 3", 3)
    print (f"time {time.perf_counter() , start} sec")

async def paralel_timers():
    start = time.perf_counter()
    await asyncio.gather(
        timer("timer 1 ", 1),
        timer("timer 2 ", 2),
        timer("timer 3 ", 3),
    )
    print(f"Время: {time.perf_counter() , start} сек.")


async def cook(dish,sec):
    await asyncio.sleep(sec)
    print(f'ready {dish} in { sec}')

async def kitchen ():
    await asyncio.gather (
        cook("soup", 1),
        cook("steak", 3),
        cook("smoked salmon", 1.5),
    )

async def main ():
    await sequen_timers()
    await paralel_timers()
    await kitchen ()

asyncio.run(main())
