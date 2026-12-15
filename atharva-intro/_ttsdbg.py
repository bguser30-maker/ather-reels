import asyncio, edge_tts

async def m():
    com = edge_tts.Communicate("Hello there, my name is Atharva Khare.", "en-US-AndrewNeural")
    n = 0
    async for c in com.stream():
        if c["type"] != "audio":
            print(c["type"], repr(c.get("text")), c.get("offset"))
            n += 1
    print("events", n)

asyncio.run(m())
