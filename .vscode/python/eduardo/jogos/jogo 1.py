from  tkinter import*

valorclick=1
count=valorclick-1
lojaacionada = False 

def zerar():
    global count
    count=0
    label.config(text=str(count))

def click():
    global count
    count += valorclick  
    label.config(text=str(count))
    
def dc():
    global valorclick, count
    if count >= 50:
        count -= 50
        valorclick *= 2
        label.config(text=str(count))
        #.config(state="disabled")

def tc():
    global valorclick, count
    if count >=100 :
        count -= 100
        valorclick=1
        valorclick *= 3
        label.config(text=str(count)) 

    else:
        print("Pontos insuficientes")

def art():
    f = Toplevel(Window)
    f.config(background="red")
    douclick = Button(f, text="2x", bg="red", fg="orange", command=dc) 
    triclick = Button(f,font="3x", bg="red", fg="orange",command=tc)
    douclick.pack()
    triclick.pack()


Window=Tk()
Window.config(background="red")
but2=Button(Window, text="loja", font=("monospace",20), bg="red", fg="orange")
but2.config(command=art)
label=Label()
label.config(text=count, bg="red", fg="orange")
label.config(font=("Arial",40))

button=Button(Window, text="me aperte!!!")
button.config(bg="red",
              fg="orange",
              activebackground="orange",
              activeforeground="red" )
button.config(font=("Ink Free",50,"bold"))
button.config(relief="raised")
button.config(command=click)
button.config(compound="top")

but2.config(activebackground="orange", activeforeground="red")

but2.pack()
button.pack()
label.pack()

Window.mainloop()