from tkinter import *

Window = Tk()
#Window.geometry("450x450")
Window.title("usuario")
Window.config(background="black")

icon = PhotoImage(file="icon.png")
Window.iconphoto(True, icon)

photo=PhotoImage(file="photo.png")
label = Label(Window, text="hello world",
               font=("Arial",40,"bold"),
               fg="#00ff00",
               bg="black",
               relief=RAISED,
               bd=10,
               image=photo,
               compound="bottom"
               )




            

label.pack()

Window.mainloop()