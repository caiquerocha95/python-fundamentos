def formatar_reais (valor):
    return f" R$ {valor:.2f}".replace(".",",") # Relembrando que :.2f é para ter o resultado depois do ponto e o .replace é para trocar o PONTO pela VÍRGULA

preco_camisa = 59.9
preco_tenis = 199.5

print ("Preço da camisa:", formatar_reais (preco_camisa)) # Lembrando que esse formato ', formatar_reais (preco_camisa)' é o mesmo que print (f"Preço da camisa:"{preco_camisa}")
print ("Preço do tênis:", formatar_reais (preco_tenis))