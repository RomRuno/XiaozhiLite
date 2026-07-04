import asyncio

from logger import log
from websocket_server import start_server


async def main():

    log("===================================")
    log("      Xiaozhi Lite Server v0.2")
    log("===================================")

    await start_server()


if __name__ == "__main__":
    asyncio.run(main())