import tkinter as tk
from tkinter import scrolledtext
import asyncio
import re
import webbrowser

class chatUI:
    def __init__(self, sendCallBack, uid):
        # ui obj init stuff
        self.sendCallBack = sendCallBack
        self.uid = uid

        # tkinter initial stuff
        self.win = tk.Tk()
        self.win.geometry("585x323")
        self.win.title('PyChatti: ' + uid)
        self.win.resizable(False, False)

        def on_closing():
            asyncio.get_running_loop().stop()

        self.win.protocol("WM_DELETE_WINDOW", on_closing)

        # text area stuff
        self.text_area = scrolledtext.ScrolledText(self.win, 
                                            wrap = tk.WORD, 
                                            width = 55, 
                                            height = 12, 
                                            font = ("Times New Roman",
                                                    15))

        self.text_area.grid(column = 0, pady = 10, padx = 10, columnspan=2)
        self.text_area.config(state='disabled')
        self.text_area.tag_config("link", foreground="blue", underline=True)
        self.text_area.tag_bind("link", '<1>', self.openHLink)

        # message stuff
        self.msg_var = tk.StringVar()
        self.msg_entry = tk.Entry(self.win, textvariable=self.msg_var, width=80).grid(row=1, column=0)
        self.msg_button = tk.Button(self.win, text=('send'), command=self.sendClick, width=8).grid(row=1, column=1)

        def enterHandler(event):
            #print('event', event)
            self.sendClick()

        self.win.bind('<Return>', enterHandler)


    # get hyper link from tkinter tag
    def openHLink(self, event):
        start, end = self.text_area.tag_prevrange("link",
        self.text_area.index("@%s,%s" % (event.x, event.y)))
        #print(self.text_area.get(start, end))
        webbrowser.open(self.text_area.get(start, end))


    # async callback to sending server the message, msg_var
    def sendClick(self):
        if(len(self.msg_var.get()) == 0):
            return
        
        loop = asyncio.get_event_loop()
        loop.create_task(self.sendCallBack(self.msg_var.get()))

        self.msg_var.set('')


    # called from recive_loop
    def updateTitle(self, online):
        self.win.title(f"PyChatti | {self.uid} | online: {online}")

    # checks if url param is url(http/https) with regex copied from some stackoverflow question.
    # returns url start stop index as typle so we can tag that area
    def checkForUrl(self, url):
        regex = r'https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)'
        result = re.search(regex, url)
        if(result != None):
            return result.span()
        else:
            return (None, None)


    # this function is called from async message recive_loop
    # add message to chat text_area, handles hyperlinks also
    def addMessage(self, message):
        # area is disable from user input so we temporarily enable it so we can write to it.
        self.text_area.config(state='normal')

        # if message is sent by user its uuid::stuff
        try:
            name, msg = message.split('::')
            
            # seperate name uid from message and color it
            color = f"#{name[:6]}"
            self.text_area.tag_config(name, foreground=color)
            self.text_area.insert(tk.END, name + ': ', name)

            #check if message contains link
            slink, elink = self.checkForUrl(msg)
            if(slink != None and elink != None):
                self.text_area.insert(tk.END, msg[:slink])
                self.text_area.insert(tk.END, msg[slink:elink], 'link')
                self.text_area.insert(tk.END, msg[elink:] + '\n')
            else:
                self.text_area.insert(tk.END, msg + '\n')

        except ValueError:
            # when server broadcasts something then it doesnt contain uid::message
            self.text_area.insert(tk.END, message + '\n')

        self.text_area.config(state='disabled')
        self.text_area.see(tk.END)


    # Asynchronously update tkinter ui every 50ms
    async def main_loop(self):
        while True:
            self.win.update()
            await asyncio.sleep(0.05)


'''
def send_thing(message):
    print('nice send:', message)

if __name__ == '__main__':
    ui = chatUI(send_thing)
    ui.win.mainloop()
'''