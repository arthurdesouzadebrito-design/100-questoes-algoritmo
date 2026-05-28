def q_45():
    print("=" * 50)
    
    inicio = int(input("Digite o primeiro Valor: "))
    fim = int(input("Digite o último Valor: "))
    incremento = int(input("Digite o incremento: "))
    
    # Se início é maior que fim, vamos de trás para frente
    if inicio > fim:
        print("Contagem: ", end="")
        numero = inicio
        while numero >= fim:
            print(numero, end=" ")
            numero = numero - incremento
    else:
        print("Contagem: ", end="")
        numero = inicio
        while numero <= fim:
            print(numero, end=" ")
            numero = numero + incremento
    
    print("Acabou!")
    print()
