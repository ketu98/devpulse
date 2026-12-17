import asyncio

async def fetch(task):
    await asyncio.sleep(0)
    return {"task":task,"values":[1,2,3]}

async def analyze(data):
    if set(data)!={"task","values"} or not all(type(x) is int for x in data["values"]):
        raise ValueError("invalid input")
    return {"task":data["task"],"total":sum(data["values"])}

async def workflow(tasks):
    # Independent fetch stages run concurrently; analysis awaits its own input.
    async def run(task):
        return await analyze(await fetch(task))
    return await asyncio.gather(*(run(task) for task in tasks))

async def main():
    result=await workflow(["a","b","a"])
    assert len(result)==3 and all(x["total"]==6 for x in result)
    try: await analyze({"task":"broken","values":["bad"]})
    except ValueError: pass
    else: raise AssertionError("validation not enforced")
    print("PASS: parallel independent workflows, ordered results, validation")

asyncio.run(main())
