'''import  tkinter as tk

janela = tk.Tk()
janela.title("Minha Tela Python")
janela.geometry("500x300")

# Nest aparte vai tudo o codigo que aparece na GUI
label = tk.Label(janela, text="Minha Tela Python", font=("Arial", 15))
label.pack(pady=20)

def clique_botao():
    print("Clique no botao")

botao = tk.Button(janela, text="Clique aqui...", font=("arial", 14), command=clique_botao)
botao.pack(pady=10)
janela.mainloop()
'''
'''import tkinter as tk
from dateutil.tz import win
win = tk.Tk()
y=0
def sayHi():
    global y
    y += 1
    print(y)
win.geometry("200x100")
win.title("Minha Tela Python")
b = tk.Button(win, text="Clik here", font=("Arial", 14), command=sayHi)
b.pack(pady=10)
win.mainloop()
'''
from tkinter import *
root = Tk()
root.title("Minha Tela Python")
root.geometry("500x300")
root.mainloop()