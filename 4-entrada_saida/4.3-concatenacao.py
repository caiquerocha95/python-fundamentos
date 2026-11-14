# Criando as variáveis
numero1 = float(input ("Digite um número: ")) #float é para somar números quebrados e int como números inteiros
numero2 = float(input ("Digite outro número: "))

# Realizando a soma do número1 com o número2
resultado = numero1 + numero2

# Apresentando o resultado da soma ao usuário

print("Resultado da soma: ",int(resultado)) # opção01: Coloca uma vírgula para separar o que é vírgula e o que é texto (Modelo mais antigo)
print(f"Resultado da soma: {int(resultado)}") # opção02: Coloca o fstring (Modelo mais utilizado)

# Testando o tipo de dado, durante a entrada do usuário
idade = input("Digite sua idade: ")
print(type(idade))

