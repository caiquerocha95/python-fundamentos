opcao = ""

while opcao!= "0":
    print(" --- MENU DO APLICATIVO ---")
    print("1 - Ver Saldo")
    print("2 - Fazer Recarga")
    print("3 - Suporte ao cliente")
    print("0 - Sair")

    opcao = input("Escolha uma opção:").strip()

    if opcao =="1":
        print ("Seu saldo é R$ 45,00.")
    elif opcao =="2":
        print("Recarga efetuada com sucesso!")
    elif opcao =="3":
        print("Conectando com atendente...")
    elif opcao =="0":
        print("Saindo do sistema. Até logo!")
    else:
        print("Opção invalida: Tente novamente")
