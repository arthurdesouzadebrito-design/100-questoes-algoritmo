def q_82():
    
    
    notas = []
    for i in range(10):
        nota = float(input(f'Nota do aluno {i+1}: '))
        notas.append(nota)
    
    soma = 0
    for nota in notas:
        soma = soma + nota
    media = soma / 10
    
    acima_media = 0
    for nota in notas:
        if nota > media:
            acima_media = acima_media + 1
    
    maior_nota = notas[0]
    for nota in notas:
        if nota > maior_nota:
            maior_nota = nota
    
    posicoes_maior = []
    for i in range(10):
        if notas[i] == maior_nota:
            posicoes_maior.append(i)
    
    print('=' * 50)
    print('RESULTADOS')
    print('=' * 50)
    print('a) Média da turma:', media)
    print('b) Alunos acima da média:', acima_media)
    print('c) Maior nota:', maior_nota)
    print('d) Posições da maior nota:', posicoes_maior)