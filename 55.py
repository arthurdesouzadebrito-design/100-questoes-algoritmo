def q_55():
    import random
    #eu sofri com o jegue do random kkkkkk
    print("=" * 50)
    
    numero_secreto = random.randint(1, 10)
    tentativa = 1
    acertou = False
    
    while tentativa <= 4:
        numero = int(input(f"Tentativa {tentativa} - Digite um número entre 1 e 10: "))
    
        if numero == numero_secreto:
            print(f"Parabéns! Você acertou em {tentativa} tentativa(s)!")
            acertou = True
            break
    
        elif numero < numero_secreto:
            print("Seu número é menor que o número secreto. Tente novamente!")
    
        else:
            print("Seu número é maior que o número secreto. Tente novamente!")
    
        tentativa = tentativa + 1
    
    if not acertou:
        print(f"Você perdeu! O número secreto era {numero_secreto}")
    
    print()