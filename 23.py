def q_23():
    nome = input("Nome do cliente: ")
    sexo = input("Sexo (M/F): ").strip().upper()
    valor = float(input("Valor das compras: R$"))
    
    if sexo == 'F':
            desconto = 0.13
    else:
            desconto = 0.05
    
    preco_final = valor * (1 - desconto)
    print(f"Cliente: {nome}")
    print(f"Valor original: R${valor:.2f}")
