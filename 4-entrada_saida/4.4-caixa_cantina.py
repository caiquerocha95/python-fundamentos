# --- Resolução do exercício 1 ---
# ----Caixa Cantina ----

produto = input("Digite o nome do produto: ")
preco = float(input("Digite o preço unitário: "))
quantidade = int(input("Digite a quantidade: "))

total = preco * quantidade
total_br = f"{total:.2f}".replace('.',',') # O ponto replace transforma o o que eu tenho atualmente e transforma em outra coisa que eu quero

print ("--- RESUMO DO PRODUTO ---")
print (f"Produto: {produto.title()}") # Apenas lembrando que o title é para transformar a primeira letra do texto de Minusculo para Maiusculo
print (f"Quantidade: {quantidade}")
print (f"Total a pagar: R$ {total_br}")