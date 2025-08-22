import asyncio
import websockets
from websockets.asyncio.client import connect

from tktesting2 import chatUI

import sys


# async input
# https://stackoverflow.com/questions/58454190/python-async-waiting-for-stdin-input-while-doing-other-stuff
async def ainput(string: str) -> str:
    await asyncio.to_thread(sys.stdout.write, '')
    return (await asyncio.to_thread(sys.stdin.readline)).rstrip('\n') #remvoe next line


async def create_connection():
    try:
        connection = await connect("ws://localhost:8765")
    except ConnectionRefusedError as e:
        print('connection refused:', e)
        return None

    return connection


async def recive_loop(connection, callback):
    async for message in connection:
        #print(message)
        callback(message)


async def send_message(connection, message):
    response = await connection.send(message)


async def send_loop(connection, message):
    while True:
        await connection.send(message)
        await asyncio.sleep(2)


async def main():
    connection = await create_connection()
    print('connection:', connection)

    async def sendMessage(message):
        print('msg:',message)
        await connection.send(message)

    ui = chatUI(sendMessage)

    asyncio.create_task(recive_loop(connection, ui.addMessage))


    #await connection.send('hello')
    #asyncio.create_task(send_loop(connection, 'hello123'))

    #asyncio.create_task(ui.win.mainloop())

    #ui.win.mainloop()
    asyncio.ensure_future(ui.main_loop())

    await asyncio.Event().wait()


if __name__ == '__main__':
    asyncio.run(main())