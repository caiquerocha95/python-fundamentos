# Exemplo Alerta de temperatura do motor

temperatura_motor = float(input("Digite a temperatura do motor (°C):"))

alerta = temperatura_motor > 85.0

# Checagem simples
if alerta:
    print("ALERTA: Motor operando acima da temperatura limite!")
    print("Ligue o sistema de refrigeração secundário.")

print("Monitoramento concluído")