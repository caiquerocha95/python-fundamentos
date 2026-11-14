# Solicitando dados do veículo

combustivel = float(input("Quantidade de combústivel: "))
pneus_calibrados = input("Os pneus estão calibrados (sim/nao):").lower().strip() #Função lower é para letras minusculas e strip remove espaços vazios antes e depois da resposta
documento_ok = input("A documentação está em dia? (sim/nao):").lower().strip()

# Checagem individual (Retorna True ou False)
combustivel_suficiente = combustivel >= 10.0
pneus_ok = pneus_calibrados == "sim"
documento_regularizado = documento_ok == "sim"

# Combinação lógica para liberação da viagem
viagem_liberada = combustivel_suficiente and pneus_ok and documento_regularizado

# Apresentando o status e liberação da viagem
print("\n----STATUS DE SEGURANÇA PARA A VIAGEM----")
print(f"1. Combustível suficiente (>10L): {combustivel_suficiente}")
print(f"2. Pneus calibrados: {pneus_ok}")
print(f"3. Documentação regularizada: {documento_regularizado}")
print(f"\n Viagem liberada: {viagem_liberada}")