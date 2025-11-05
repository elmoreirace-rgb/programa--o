from tkinter import*

def backspace():
    entry.delete(len(entry.get())-1, END)

def delete():
    entry.delete(0, END)

def submit():
    username = entry.get()
    print(username)


windows = Tk()

button1 = Button(windows, text="enviar", font=("Arial", 10), command=submit, compound=RIGHT)

button2 = Button(windows, text="apagar", font=("arial",10), command=delete, compound=RIGHT)

button3 = Button(windows, text="voltar", font=("arial",10), command=backspace, compound=RIGHT)

entry = Entry(windows,font=("Ink Free",50), bg="#111111", fg="#00ff00", width=15)

entry.pack()
button1.pack(side= RIGHT)
button2.pack(side= LEFT)
button3.pack(side= LEFT)
windows.mainloop()