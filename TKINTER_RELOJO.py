import tkinter as tk
import datetime

class Tela:
    def __init__(self, master):
        self.nosTela = master
        self.lblRelogio = tk.Label(self.nosTela, font=("Arial", 18), fg = "blue", bg = "white")
        self.lblRelogio.pack(pady = 30, padx=30)
        self.alteracao()

    def alteracao(self):
        agora = datetime.datetime.now()
        self.lblRelogio["text"] = agora.str  time("%H:%M:%S")
        self.nossaTela.after(1000, self.alteracao)

janelaRaiz = tk.Tk()
Tela(janelaRaiz)
janelaRaiz.mainloop()