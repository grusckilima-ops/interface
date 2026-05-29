from tkinter import *


janela = Tk()


janela.title("Minha Janela no VS Code")
janela.geometry("400x300")


texto = Label(janela, text="Olá! Esta janela está rodando pelo VS Code.", font=("Arial", 12))
texto.pack(pady=50) 


janela.mainloop()
