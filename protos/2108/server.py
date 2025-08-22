import asyncio
from websockets.asyncio.server import serve, broadcast
from websockets.exceptions import ConnectionClosedOK, ConnectionClosedError

PORT = 8765

connected = set()

def get_hex(wbs):
    return wbs.id.hex[:8]

async def echo(websocket):
    print('new connection:', websocket.id)
    #print(dir(websocket.id))
    connected.add(websocket)

    await websocket.send(get_hex(websocket)) #initial handshake
    
    broadcast(connected, f"{get_hex(websocket)} has joined the chat, online {len(connected)} chatters.")

    while True:
        try:
            message = await websocket.recv()
            print(f"{get_hex(websocket)}:{message}")
            broadcast(connected, f"{get_hex(websocket)}::{message}")
        except (ConnectionClosedOK, ConnectionClosedError):
            print('closed connection', websocket.id)
            connected.remove(websocket)
            broadcast(connected, f"{get_hex(websocket)} left the chat, online {len(connected)} chatters.")
            break
    
    
async def main():
    async with serve(echo, "localhost", 8765) as server:
        await server.serve_forever()
        


if __name__ == "__main__":
    print('Server listening on Port:', PORT)
    asyncio.run(main())
