def q_79():
    
    vetor = [int(input(f'Numero {i+1}: ')) for i in range(10)]
    pares = [(v, i) for i, v in enumerate(vetor) if v % 2 == 0]
    print('Pares:', pares)