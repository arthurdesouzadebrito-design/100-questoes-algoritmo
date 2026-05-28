def q_49():
    
    pares = 0
    impares = 0
    contador = 1
    while contador <= 6:
        numero = int(input(f"Digite o {contador}º numero: "))
        if numero % 2 == 0:
            pares = pares + 1
        else:
            impares = impares + 1
        contador = contador + 1
    
    print(f"Numeros pares: {pares}")
    print(f"Numeros impares: {impares}")
    print()