with open("historico_vendas.txt","a",encoding="utf-8") as arquivo: #encoding aceita emoji e acentos dentro da nossa lingua portugues
    
    while True:
        produto = input ("Qual produto foi vendido?")
        valor = input ("Qual o valor do produto?")

        arquivo.write(f"{produto} - R$ {valor}\n")
        continuar = input ("Deseja continuar? (S/N)")
    
        if continuar.upper() =="N":
            break


print("Dados registrados com sucesso!")