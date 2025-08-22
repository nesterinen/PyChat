import asyncio
from websockets.asyncio.server import serve, broadcast
from websockets.exceptions import ConnectionClosedOK, ConnectionClosedError
import secrets
import json

'''
import logging
logging.basicConfig(
    format="%(asctime)s %(message)s",
    level=logging.DEBUG,
)
'''

PORT = 8765

connected = {}

# gets id from websocket, used as username and username color at client.
def get_hex(wbs):
    return wbs.id.hex[:8]


def broadcaster(message):
    connections = set()
    for iterator in connected.values():
        connections.add(iterator['connection'])

    if type(message) is dict or type(message) is list:
        broadcast(connections, json.dumps(message))
    else:
        broadcast(connections, message)


def get_names():
    names = []
    for iterator in connected.values():
        names.append(iterator['name'])
    return names


async def echo(websocket):
    print('new connection:', websocket.id)

    name = get_hex(websocket)
    key = secrets.token_urlsafe(12)
    connected[key] = {
        'connection': websocket, 
        'name': name
    }

    await websocket.send(name) #initial handshake

    broadcaster(f"{name} has joined the chat")
    broadcaster({"online_users":get_names()})

    try:
        while True:
            message = await websocket.recv()
            print(f"{name}:{message}")
            broadcaster(f"{name}::{message}")
    except (ConnectionClosedOK, ConnectionClosedError):
        print('closed connection', websocket.id)
        broadcaster(f"{name} left the chat")
    finally:
        del connected[key]
        broadcaster({"online_users":get_names()})
    
    
async def main():
    async with serve(echo, "localhost", 8765) as server:
        await server.serve_forever()
        

if __name__ == "__main__":
    print('Server listening on Port:', PORT)
    asyncio.run(main())