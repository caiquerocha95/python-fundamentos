resposta = input ("Deseja ativar as notificações? (S/N):").strip().upper() # .STRIP tira os espaços do começo e final da resposta .UPPER deixa em caixa alta

while resposta not in ("S","N"):
    print ("Opção inválida!")
    resposta = input ("Deseja ativar as notificações? (S/N):").strip().upper()

print (f"Opção registrada: {resposta}")