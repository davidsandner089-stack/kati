# server.py
import asyncio
import websockets
from datetime import datetime

async def handle(websocket):
    async for message in websocket:
        timestamp = datetime.utcnow().isoformat()
        print(f"[{timestamp}] Received: {message}")
        # Save to file or DB here
        with open("logs.txt", "a") as f:
            f.write(f"{timestamp}\n{message}\n")

async def main():
    async with websockets.serve(handle, "0.0.0.0", 8765) as server:
        print("WebSocket server running on wss://your-domain:8765")

if __name__ == "__main__":
    asyncio.run(main())