def q_91():
    money = float(input("Quanto dinheiro você tem na carteira (R$)? "))
    
    cotacao = 3.45
    
    dolares = money / cotacao
    
    print(f"Com R${money:.2f} você pode comprar US${dolares:.2f}")
