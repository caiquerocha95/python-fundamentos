# Lote 255 componentes precisa ser dividido igualmente entre 4 operadores | Criando as variáveis
total_componentes = 255
OPERADORES = 4

# Quantos componentes inteiros cada operador vai processar

qtd_operador = total_componentes // OPERADORES

# Quantos componentes restarão no lote de sobra

sobra_componentes = total_componentes % OPERADORES

# Resultado

print(f"Cada operador processará {qtd_operador} componentes e a quantidade de lote que vai sobrar será {sobra_componentes} componentes")