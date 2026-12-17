import asyncio
from collections import defaultdict, deque

class Chat:
    def __init__(self):
        self.history = defaultdict(lambda: deque(maxlen=2))
        self.locks = defaultdict(asyncio.Lock)
    async def stream(self, session, prompt):
        async with self.locks[session]:
            reply = []
            for word in ("Mock answer to: " + prompt).split():
                await asyncio.sleep(0)
                reply.append(word)
                yield word
            self.history[session].append((prompt, " ".join(reply)))

async def main():
    chat = Chat()
    async def collect(session, prompt):
        return [part async for part in chat.stream(session, prompt)]
    a,b = await asyncio.gather(collect("a","one"), collect("b","two"))
    assert a[-1] == "one" and b[-1] == "two"
    await collect("a","three")
    await collect("a","four")
    assert [p for p,_ in chat.history["a"]] == ["three","four"]
    assert len(chat.history["b"]) == 1
    print("PASS: async streaming, bounded history, isolated sessions")

asyncio.run(main())
