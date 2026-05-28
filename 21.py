def q_21():
    
    
    
    ano = int(input("Digite um ano: "))
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        print(f"{ano} É um ano BISSEXTO.")
    else:
        print(f"{ano} NÃO é um ano bissexto.")