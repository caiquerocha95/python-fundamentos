def calcular_media(nota1,nota2,nota3):
    media_aluno = (nota1 + nota2 + nota3) / 3
    return media_aluno

nome_aluno = input ("Digite o nome do aluno:")
nota_um = float(input ("Digite a primeira nota do aluno:")) #Nesse caso colocar float, pois vamos realizar a soma
nota_dois = float(input ("Digite a segunda nota do aluno:"))
nota_tres = float(input ("Digite a terceira nota do aluno:"))

media = calcular_media(nota_um,nota_dois,nota_tres)

if media >=7:
    print(f"A média do aluno {nome_aluno} é {media}")
    print("Aprovado!")

else:
    print(f"O aluno {nome_aluno} foi reprovado!")
 