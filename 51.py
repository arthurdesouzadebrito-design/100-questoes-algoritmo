def q_51():
    
    
    maior_preco = 0
    menor_preco = float('inf') 
    contador = 1
    
    while contador <= 8:
        preco = float(input(f"Digite o preco do {contador}º produto: R$ "))
        
        if preco > maior_preco:
            maior_preco = preco
        
        if preco < menor_preco:
            menor_preco = preco
        
        contador = contador + 1
    
    print(f"Maior preco: R$ {maior_preco:.2f}")
    print(f"Menor preco: R$ {menor_preco:.2f}")
    print()