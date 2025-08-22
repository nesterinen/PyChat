import tkinter as tk
from tkinter import scrolledtext

win = tk.Tk()
win.geometry("435x275")

text_area = scrolledtext.ScrolledText(win, 
                                      wrap = tk.WORD, 
                                      width = 40, 
                                      height = 10, 
                                      font = ("Times New Roman",
                                              15))

text_area.grid(column = 0, pady = 10, padx = 10, columnspan=2)
text_area.config(state='disabled')

msg_var = tk.StringVar()
msg_entry = tk.Entry(win, textvariable=msg_var, width=58).grid(row=1, column=0)

def sendClick():
    if(len(msg_var.get()) == 0):
        return
    
    text_area.config(state='normal')
    text_area.insert(tk.END, msg_var.get() + '\n')
    text_area.config(state='disabled')

    text_area.see(tk.END)

    msg_var.set('')

msg_button = tk.Button(win, text=('send'), command=sendClick).grid(row=1, column=1)

def enterHandler(event):
    #print('event', event)
    sendClick()

win.bind('<Return>', enterHandler)

win.mainloop()

'''
window = tk.Tk()
window.geometry("800x600")

tk.Label(window, text='testing').grid(row=0, column=0)

#field = tk.Label(window)
#field.grid(row=1, column=0)

input_var = tk.IntVar()
entry = tk.Entry(window, textvariable=input_var).grid(row=0, column=1)

def onClick():
    print('clicked')


tk.Button(window, text=('button'), command=onClick).grid(row=1, column=0)

window.mainloop()
'''