import asyncio
import json
import websockets

from logger import log
from config import CONFIG


async def client_handler(websocket):
    client = websocket.remote_address

    log(f"Connected: {client}")

    try:
        async for message in websocket:

            if isinstance(message, bytes):
                log(f"Binary packet: {len(message)} bytes")
                continue

            log("RX:")
            log(message)

            try:
                packet = json.loads(message)

                reply = {
                    "type": "hello_ack",
                    "status": "ok"
                }

                await websocket.send(json.dumps(reply))

                log("TX:")
                log(json.dumps(reply))

            except Exception as e:
                log(f"JSON error: {e}")

    except Exception as e:
        log(f"Disconnected: {e}")


async def start_server():
    server = await websockets.serve(
        client_handler,
        CONFIG["server"]["host"],
        CONFIG["server"]["port"],
    )

    log("WebSocket server started")

    await server.wait_closed()