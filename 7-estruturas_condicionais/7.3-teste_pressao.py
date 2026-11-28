# Recebendo dados da pressão
pressao_bar = float (input("Digite a pressão do sistema hidráulico (bar):"))

if pressao_bar < 10.0:
    print("STATUS: Pressão baixa (Aguardando carga do compressor)")
elif pressao_bar <= 25.00:
    print("STATUS: Pressão normal (Sistema operando perfeitamente)")
elif pressao_bar <= 35.00:
    print("STATUS: Alerta de sobrepressão (Atenção ao operador)")
else:
    print("STATUS: PARADA DE EMERGÊNCIA! Pressão em nível critico!")