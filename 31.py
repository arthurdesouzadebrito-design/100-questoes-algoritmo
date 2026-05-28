def q_31():
    print("=" * 50)
    import random
    
    opcoes = {1: "Pedra", 2: "Papel", 3: "Tesoura"}
    
    eu = int(input("1-Pedra 2-Papel 3-Tesoura: "))
    pc = random.randint(1, 3)
    
    print("Você escolheu:", opcoes[eu])
    print("PC escolheu:", opcoes[pc])
    
    if eu == pc:
      print("Empte!")
    
    elif (eu == 1 and pc == 3) or (eu == 2 and pc == 1) or (eu == 3 and pc == 2):
       print("VOCÊ GANHOU!")
         
    else: 
       print(" VOCE GANHOU!")
    
