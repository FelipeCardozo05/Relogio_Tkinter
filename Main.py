from tkinter import *
import time
def relogio():
    hora = time.strftime('%H:%M:%S')
    Janela.after(1000, relogio)
    Visor.config(text=hora)

Janela = Tk()  
Janela.title('relogio')
Visor = Label(Janela,font=('Arial', 40), bg="black", fg='lime')
Visor.pack()

relogio()
Janela.mainloop()