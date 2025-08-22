import tkinter as tk
from tkinter import scrolledtext
import asyncio

class chatUI:
    #__slots__ = ['win', 'text_area', 'msg_var', 'msg_entry', 'msg_button', 'sendClick']
    def __init__(self, sendCallBack):
        #super().__init__()

        self.sendCallBack = sendCallBack

        self.win = tk.Tk()
        self.win.geometry("435x275")

        def on_closing():
            asyncio.get_running_loop().stop()
        self.win.protocol("WM_DELETE_WINDOW", on_closing)

        self.text_area = scrolledtext.ScrolledText(self.win, 
                                            wrap = tk.WORD, 
                                            width = 40, 
                                            height = 10, 
                                            font = ("Times New Roman",
                                                    15))

        self.text_area.grid(column = 0, pady = 10, padx = 10, columnspan=2)
        self.text_area.config(state='disabled')

        self.msg_var = tk.StringVar()
        self.msg_entry = tk.Entry(self.win, textvariable=self.msg_var, width=58).grid(row=1, column=0)
        self.msg_button = tk.Button(self.win, text=('send'), command=self.sendClick).grid(row=1, column=1)

        def enterHandler(event):
            #print('event', event)
            self.sendClick()

        self.win.bind('<Return>', enterHandler)

    def sendClick(self):
        if(len(self.msg_var.get()) == 0):
            return
        
        '''
        self.text_area.config(state='normal')
        self.text_area.insert(tk.END, self.msg_var.get() + '\n')
        self.text_area.config(state='disabled')
        '''
        loop = asyncio.get_event_loop()
        loop.create_task(self.sendCallBack(self.msg_var.get()))

        #self.sendCallBack(self.msg_var.get())
        #self.text_area.see(tk.END)

        self.msg_var.set('')

    def addMessage(self, message):
        self.text_area.config(state='normal')
        self.text_area.insert(tk.END, message + '\n')
        self.text_area.config(state='disabled')
        self.text_area.see(tk.END)

    async def main_loop(self):
        while True:
            self.win.update()
            await asyncio.sleep(0.1)


def send_thing(message):
    print('nice send:', message)


if __name__ == '__main__':
    ui = chatUI(send_thing)
    ui.win.mainloop()