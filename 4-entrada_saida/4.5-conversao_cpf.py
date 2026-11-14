# Solicitando o CPF ao usuário
cpf = input("Digite o seu CPF: ")

# Realizando a remoção do ponto e traço e armazenando o CPF limpo
cpf_limpo = cpf.replace('.','').replace('-','')

# Apresentando o resultado do CPF
print(cpf_limpo)
