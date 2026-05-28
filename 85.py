def q_85():
    
    
    nomes = []
    sexos = []
    salarios = []
    
    for i in range(5):
        nome = input(f'Nome {i+1}: ')
        sexo = input(f'Sexo {i+1} (M/F): ').upper()
        salario = float(input(f'Salário {i+1}: '))
        nomes.append(nome)
        sexos.append(sexo)
        salarios.append(salario)
    
    print('Funcionarias com salário acima de R$5000:')
    for i in range(5):
        if sexos[i] == 'F' and salarios[i] > 5000:
         print(f'  {nomes[i]}, R${salarios[i]:.2f}')