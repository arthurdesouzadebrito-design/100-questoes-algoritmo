def q_84():
    
    nomes = []
    idades = []
    
    for i in range(9):
        nome = input(f'Nome {i+1}: ')
        idade = int(input(f'Idade {i+1}: '))
        nomes.append(nome)
        idades.append(idade)
    
    print('Pessoas menotes de 18 anos:')
    for i in range(9):
        if idades[i] < 18:
            print(f'  {nomes[i]}, {idades[i]} anos')