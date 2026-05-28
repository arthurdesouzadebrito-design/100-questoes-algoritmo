def q_36():
    print('=' * 50)
    print('Exercício 36:')
    print('=' * 50)
    
    horas = float(input('Horas de atividade no mês: '))
    
    if horas <= 10:
        pontos_por_hora = 2
    elif horas <= 20:
        pontos_por_hora = 5
    else:
        pontos_por_hora = 10
    
    pontos = horas * pontos_por_hora
    dinheiro = pontos * 0.05
    
    print(f'Pontos ganhos: {pontos}')
    print(f'Dinheiro ganho: R${dinheiro:.2f}')