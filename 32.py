def q_32():
    import random
    
    sorteado = random.randint(1, 5)
    chute = int(input("Adivinhe o número (1 a 5): "))
    if chute == sorteado:
            print("ACERTOU! MISEVARI 🎉")
    else:
            print(f"ERROU! O número era {sorteado}.")