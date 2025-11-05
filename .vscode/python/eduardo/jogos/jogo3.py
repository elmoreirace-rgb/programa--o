from tkinter import*

#variaveis
x = 0

#funções
def zerar():
    global x
    x = 0
    label2.config(text=str(x))

def click():
    global x, label2
    x+=1
    label2.config(text=str(x))

def exit():
    windows.destroy()

def start():
    global label2
    button1.destroy()
    button2.destroy()
    label.destroy()

    #label
    label2 =Label(windows, text=str(x), font=("Arial", 50, "bold"), background="#202020")
    label2.pack(pady=20)

    #botões
    button3 = Button(windows, text="me click!!!", font=("Arial", 100), command=click)
    button3.pack(pady=20)

    button4 = Button(windows, text="zerar", font=("Arial", 67), command=zerar, bg="#a3d9ff")
    button4.pack()

    button5 = Button(windows, text="exit", font=("Arial", 50), padx=1000, pady=500, command=exit)
    button5.pack()

#janela
windows = Tk()
windows.geometry("1051x624")
windows.title("JOGO")
windows.config(background="#202020")

#botões
button1 = Button(windows, text="start", font=("Arial", 50), background="#202020", activebackground="#202020", command=start)

button2 = Button(windows, text="exit", font=("Arial", 50), background="#202020", activebackground="#202020", command=exit)

#label
label = Label(windows, text="JOGO", font=("Arial", 80), bg="black", fg="#00ff00")
label.pack(pady=30)

#aparecer
button1.pack()
button2.pack()
windows.mainloop()