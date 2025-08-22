import asyncio
from websockets.asyncio.client import connect
import sys
import json


# async input
# https://stackoverflow.com/questions/58454190/python-async-waiting-for-stdin-input-while-doing-other-stuff
async def ainput(string: str) -> str:
    await asyncio.to_thread(sys.stdout.write, '')
    return (await asyncio.to_thread(sys.stdin.readline)).rstrip('\n') #remvoe next line


async def create_connection(url):
    try:
        connection = await connect(url)
    except ConnectionRefusedError as e:
        print('connection refused:', e)
        return None

    return connection


async def recive_loop(connection, callback):
    async for message in connection:
        try:
            message = json.loads(message)
            #print(message['hello'])
            callback(message)
        except json.JSONDecodeError:  
            callback(message)


# old send msg test function
#asyncio.create_task(send_loop(connection, 'hello123'))
async def send_loop(connection, message):
    while True:
        await connection.send(message)
        await asyncio.sleep(2)


async def main():
    # creating connection
    url = "ws://localhost:8765"
    connection = await create_connection(url) #print('connection:', connection.)

    asyncio.create_task(send_loop(connection, 'send_loop..'))

    asyncio.create_task(recive_loop(connection, print))

    await asyncio.Event().wait()



if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('closed')