def q_43():
    print("=" * 50)
    
    
    numero = 30
    while numero >= 1:
        if numero % 4 == 0:  # se for divisível por 4
            print(f"[{numero}]", end=" ")
        else:
            print(numero, end=" ")
        numero = numero - 1
    
    print()
    print()