def q_80():
    
    
    from random import randint
    vetor = [randint(1, 15) for i in range(30)]
    chave = int(input('Digite a chave: '))
    posicoes = [i for i, v in enumerate(vetor) if v == chave]
    print(f'Chave {chave} encontrada {len(posicoes)} vezes nas posições: {posicoes}')