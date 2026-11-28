# Exemplo: Inspeção de qualidade diâmetro

diametro_medido = float(input("Digite a medida do diametro da peça (mm):"))

MEDIDA_PADRAO = 50.0

if diametro_medido == MEDIDA_PADRAO:
    print("PEÇA APROVADA: Medida dentro da especificada")
else:
    print("PEÇA REJEITADA: Medida fora do padrão (Enviar para refugio)")