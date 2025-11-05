#import's
from tkinter import*
from docx import Document
import socket

#função
def criar_arquivo():
    doc = Document()
    ip = socket.gethostbyname(socket.gethostname())
    doc.add_paragraph(text=f"ip: {ip}")
    doc.save("informação.dock")

def new_windows():
    w = Tk()
    label = Label(text="virus",
                  font=("Arial", 250))

    label.pack()
    w.mainloop()

#base
criar_arquivo()
while True:
    new_windows()