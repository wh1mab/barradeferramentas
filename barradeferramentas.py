# o side='top', fill=x serve pra aba ficar no topo da janela no eixo X (horizontal)

import tkinter as tk
from tkinter import messagebox

def salvar():
    messagebox.showinfo('Ação', 'Arquivo salvo!')

janela = tk.Tk()
janela.title('Barra de Ferramentas')
janela.geometry('300x200')

toolbar = tk.Frame(janela, bg='#95A5A6')
toolbar.pack(side='top', fill='x')

tk.Button(toolbar, text='Salvar', command=salvar).pack(side='left', padx=2, pady=2)
tk.Button(toolbar, text='Sair', command=janela.quit).pack(side='left', padx=2, pady=2)

janela.mainloop()