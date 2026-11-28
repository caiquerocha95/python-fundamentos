# Criando um dicionário de produto
produto = { 
    "nome": "Teclado Mecânico",
    "preço": 250.00,
    "estoque": 15
}

# Acessando valores pela chave
print("Produto:", produto ["nome"])
print("Preço R$:", produto ["preço"])

# Adicionando ou alterando chaves/valores
produto["estoque"] = 20 # Atualiza um valor existente
produto["marca"] = "Logitech" #Cria nova chave

print("Dicionário atualizado:", produto)