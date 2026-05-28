def q_63():
    
    soma = 0
    count = 0
    menor = float('inf')
    pares = 0
    while True:
            n = float(input("Digite um numero: "))
    soma += n
    count += 1
    if n < menor:
                menor = n
    if n % 2 == 0:
     pares += 1
    cont = input("Continuar? (S/N): ").upper()
    if cont != 'S':
        print(f"a) Soma: {soma}")
    print(f"b) Menor valor: {menor}")
    print(f"c) Media: {soma/count:.2f}")
    print(f"d) Valores pares: {pares}")