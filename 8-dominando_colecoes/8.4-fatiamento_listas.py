# Criando a lista de dias
dias = ["Seg","Ter","Qua","Qui","Sex","Sab","Dom"]

# Pega dos indices 0 a 4 (Seg a Sex)
dias_uteis = dias[0:5]

# Do índice 5 até o final da lista (Sab e Dom)
fim_semana = dias[5:]

# Do início até o índice 2 (Seg a Qua)
primeiros_tres = dias [:3]

print("Dias úteis",dias_uteis)
print("Fim de Semana", fim_semana)
print("Primeiros 3 item da lista",primeiros_tres)