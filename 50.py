def q_50():
    
    
    import random
    
    numeros_sorteados = []
    acima_de_5 = 0
    divisivel_por_3 = 0
    contador = 1
    
    while contador <= 20:
        numero = random.randint(0, 10)
        numeros_sorteados.append(numero)
        
        if numero > 5:
            acima_de_5 = acima_de_5 + 1
        
        if numero % 3 == 0:
            divisivel_por_3 = divisivel_por_3 + 1
        
        contador = contador + 1
    
    print(f"a) Números sorteados: {numeros_sorteados}")
    print(f"b) Quantos números estão acima de 5: {acima_de_5}")
    print(f"c) Quantos números são divisíveis por 3: {divisivel_por_3}")
    print()
