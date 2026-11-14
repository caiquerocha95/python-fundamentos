# Contador de esteira | Iniciando o contador
contador = 0

# Simule a passagem de 3 lotes de 15 peças usando atribuição reduzida (+=) 
contador += 15
contador += 15
contador += 15

# Descarte 4 peças defeituosas usando atribuição reduzida (-=)
contador -= 4

# Exiba o total final de peças aprovadas
print(f"Total de peças aprovadas: {contador}")