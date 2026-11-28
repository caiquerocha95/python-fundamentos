# Validador de login com autenticação em duas etapas - Tudo que for um input ou texto digitado é uma str

usuario = input ("Digite o seu usuário:").strip().lower()


if usuario == "aluno":
    senha = input("Digite sua senha:")
    
    if senha == "1234":
        print ("Login realizado com sucesso!")
    else:
        print ("Senha incorreta. Tente novamente")

else: 
    print ("Usuário não encontrado")


    compras=[]