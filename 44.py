def q_44():
    print("=" * 50)
    
    
    inicio = int(input("Digite o primeiro Valor: "))
    fim = int(input("Digite o último Valor: "))
    incremento = int(input("Digite o incremento: "))
    
    print("Contagem: ", end="")
    numero = inicio
    while numero <= fim:
        print(numero, end=" ")
        numero = numero + incremento
    
    print("Acabou!")
    print()
