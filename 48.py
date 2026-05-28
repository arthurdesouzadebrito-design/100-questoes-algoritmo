def q_48():
    
    soma = 0
    contador = 1
    while contador <= 7:
        numero = int(input(f"Digite o {contador}º número: "))
        soma = soma + numero
        contador = contador + 1
    
    print(f"Soma total: {soma}")
    print()