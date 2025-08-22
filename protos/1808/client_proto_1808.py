import asyncio
import websockets
from websockets.asyncio.client import connect

import sys


# async input
# https://stackoverflow.com/questions/58454190/python-async-waiting-for-stdin-input-while-doing-other-stuff
async def ainput(string: str) -> str:
    await asyncio.to_thread(sys.stdout.write, '')
    return (await asyncio.to_thread(sys.stdin.readline)).rstrip('\n') #remvoe next line

'''
async def hello():
    async with connect("ws://localhost:8765") as websocket:
        mymessage = await ainput('msg')
        await websocket.send(mymessage)

        async for message in websocket:
            print(message)

if __name__ == "__main__":
    try:
        asyncio.run(hello())
    except KeyboardInterrupt:
        print('client closed')
'''

async def create_connection():
    try:
        connection = await connect("ws://localhost:8765")
    except ConnectionRefusedError as e:
        print('connection refused:', e)
        return None

    return connection


async def recive_loop(connection):
    async for message in connection:
        print(message)


async def send_message(connection, message):
    response = await connection.send(message)


async def send_loop(connection, message):
    while True:
        await connection.send(message)
        await asyncio.sleep(2)


async def main():
    connection = await create_connection()
    print('connection:', connection)

    asyncio.create_task(recive_loop(connection))

    #await connection.send('hello')
    asyncio.create_task(send_loop(connection, 'hello123'))

    await asyncio.Event().wait()


if __name__ == '__main__':
    #connection = asyncio.run(create_connection())
    #print('connection:', connection)
    asyncio.run(main())



'''
class Client:
    async def __init__(self, msgCallBack):
        self.msgCallBack = msgCallBack
        self.websocket = await connect("ws://localhost:8765")

    async def handler(self):
        async with connect("ws://localhost:8765") as websocket:
            self.socket = websocket
            #mymessage = await ainput('msg')
            #await websocket.send(mymessage)

            async for message in websocket:
                #print(message)
                self.msgCallBack(message)

    async def listener(self):
        async for message in self.websocket:
            self.msgCallBack(message)

    def send(self, message):
        self.websocket.send(message)

def messageCallBack(message):
    print(message)

async def main():
    client = await Client(messageCallBack)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('client closed')
'''