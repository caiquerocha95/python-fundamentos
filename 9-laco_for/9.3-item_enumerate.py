podio = ["Ana", "Bruno", "Carla"]
         
# O argumento start=1 faz a contagem começar no 1 em vez do 0
# O enumerate traz o resultado (número, elemento)

for posicao,atleta in enumerate (podio,start=1):

print (f"{posicao}° Lugar: {atleta}")

