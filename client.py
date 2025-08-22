import asyncio
from websockets.asyncio.client import connect
import json
from client_ui import chatUI



async def create_connection(url):
    try:
        connection = await connect(url)
    except ConnectionRefusedError as e:
        print('connection refused:', e)
        return None

    return connection


# runs in the background listening for message from server.
async def recive_loop(connection, message_callback, online_callback):
    async for message in connection:
        try: # message dict or list
            message = json.loads(message)

            if "online_users" in message:
                online_callback(len(message["online_users"]))
                continue

            print(message)

        except json.JSONDecodeError:  
            message_callback(message)


async def main():
    # creating connection
    url = "ws://localhost:8765"
    connection = await create_connection(url) #print('connection:', connection.)

    # initial hand shake, uid[:8] response
    initial_handshake = await connection.recv()

    # callback function for chatUI
    async def sendMessage(message):
        await connection.send(message)

    # tkinter chat ui
    ui = chatUI(sendMessage, initial_handshake)

    # bg task for reciving messages, and callback function for displaying them in tkinter
    asyncio.create_task(
        recive_loop(
            connection, 
            ui.addMessage,
            ui.updateTitle
        )
    )

    # chatUI background task
    asyncio.ensure_future(ui.main_loop())

    # idk? keeps the program running?..
    await asyncio.Event().wait()


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except RuntimeError:
        print('tkinter closed => runtime error. todo')