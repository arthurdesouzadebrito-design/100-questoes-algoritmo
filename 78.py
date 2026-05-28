def q_78():
    
    
    vetor = [int(input(f'Número {i+1}: ')) for i in range(15)]
    print('Vetor:', vetor)
    print('Multiplos de 10 nas posicoes:', [i for i, v in enumerate(vetor) if v % 10 == 0])