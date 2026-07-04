import asyncio
import websockets

async def test():
    async with websockets.connect("ws://127.0.0.1:8000") as ws:
        await ws.send('{"type":"hello"}')
        reply = await ws.recv()
        print(reply)

asyncio.run(test())