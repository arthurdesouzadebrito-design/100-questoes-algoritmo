def q_70():
    
    termo1 = 1
    termo2 = 1
    
    print(termo1, termo2, end=' ')
    
    for c in range(8):
        termo3 = termo1 + termo2
        print(termo3, end=' ')
        # Trocar: o 2 vira o 1, e o 3 vira o 2
        termo1 = termo2
        termo2 = termo3
    
    print()