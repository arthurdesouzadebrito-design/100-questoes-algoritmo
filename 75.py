def q_75():
    
    vetor = [1, 1]
    for i in range(2, 15):
        vetor.append(vetor[i-1] + vetor[i-2])
    print('Valores:', vetor)
    print('Índices:', list(range(15)))