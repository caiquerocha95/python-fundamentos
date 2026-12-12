import tkinter as tk # O que significa adicionar o AS? Ele é uma abreviação ou apelido que eu dou para o meu tkinter nesse exemplo.

janela = tk.Tk() # O Tk é função que está dentro do tkinter
janela.title ("Meu Primeiro Programa Gráfico")
janela.geometry("400x200") # Largura x Altura em pixels

rotulo = tk.Label (janela,text="Olá! Esta é uma janela gráfica.",font=("Arial",12)) # Label é um texto exibido na tela. Nessa etapa font=("Arial",12) 12 é o tamanho da fonte
rotulo.pack(pady=20) #Espaçamento da nossa imagem

janela.mainloop() #Para manter a janela aberta 