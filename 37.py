def q_37():
    print('=' * 50)
    print('Exercício 37:')
    print('=' * 50)
    
    salario = float(input('Salário atual: R$'))
    genero = input('Gênero (M/F): ').upper()
    anos = int(input('Anos na empresa: '))
    
    if genero == 'F':
        if anos < 15:
            aumento = 0.05
        elif anos <= 20:
            aumento = 0.12
        else:
            aumento = 0.23
    else:
        if anos < 20:
            aumento = 0.03
        elif anos <= 30:
            aumento = 0.13
        else:
            aumento = 0.25
    
    novo_salario = salario + (salario * aumento)
    
    print(f'Novo salário: R${novo_salario:.2f}')