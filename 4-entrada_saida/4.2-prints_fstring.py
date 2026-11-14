nome = "Mariana"
curso = "fundamentos de python"
preco = 49.9
codigo_peca = 7

print("Aluna:",nome," | Curso: ",curso.title())
print(f"Aluno: {nome} | Curso: {curso.title()}")  #title serve para converter a primeira letra em maiuscula

print(f"Valor original (ponto): R$ {preco:.2f}".replace('.',',')) #2f significa dois pontos flutuantes

print(f"Código da peça: #{codigo_peca:05d}") #05d coloca os dígitos antes do 7
