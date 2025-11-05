from tkinter import*

#varieveis
x = 0

#funções
def sair():
    windows.destroy()

def ganhar():
    global widget
    if x >= 100:
        for widget in windows.winfo_children():
            widget.destroy()
        Label(windows,
             text="você ganhou!!!",
             font=("Comic Sans MS", 125),
             background="gray").pack()
        button4 = Button(windows, text="sair", font=("Arial", 67), command=sair, background="gray", activebackground="gray")
        button4.pack(pady=67)
    else:
        w=Label(windows, text="Pontos insuficientes!!!",font=("Arial", 20)).pack()
        y = True
        if y == True:
            widget.destroy()

def zerar():
    global x
    x = 0
    label.config(text=str(x))

def click():
    global x
    x+=1
    label.config(text=str(x))

#janela
windows = Tk()
windows.title("app")
windows.geometry("1051x624")
windows.config(background="gray")

#botões
button1 = Button(windows,
                text="+",
                font=("Arial",100),
                command=click)

button2 = Button(windows, 
                 text="zerar", 
                 font=("Arial", 50),
                 bg="#a3d9ff",
                 activebackground="#a3d9ff",
                 command=zerar)

button3 = Button(windows, 
                 text="fim do jogo custo: 100",
                 font=("Arial", 50),
                 bg="#202020",
                 activebackground="#202020",
                 command=ganhar)

#label
label = Label(text= str(x))
label.config(font=("monospace",40),
             bg="gray")

#aparecer
label.pack()
button1.pack()
button2.pack()
button3.pack()
windows.mainloop()