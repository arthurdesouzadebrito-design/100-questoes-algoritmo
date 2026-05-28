def q_53():
    
    homens = 0
    mulheres = 0
    soma_idades = 0
    soma_idades_homens = 0
    homens_quantidade = 0
    mulheres_maiores_20 = 0
    contador = 1
    
    while contador <= 5:
        idade = int(input(f"Digite a idade da {contador}ª pessoa: "))
        sexo = input(f"Digite o sexo (M/F): ").upper()
        
        soma_idades = soma_idades + idade
        
        if sexo == 'M':
            homens = homens + 1
            soma_idades_homens = soma_idades_homens + idade
            homens_quantidade = homens_quantidade + 1
        else:
            mulheres = mulheres + 1
            if idade > 20:
             mulheres_maiores_20 = mulheres_maiores_20 + 1
        
        contador = contador + 1
    
    media_geral = soma_idades / 5
    media_homens = soma_idades_homens / homens_quantidade if homens_quantidade > 0 else 0
    
    print(f"a) Homens cadastrados: {homens}")
    print(f"b) Mulheres cadastradas: {mulheres}")
    print(f"c) Média de idade do grupo: {media_geral:.1f} anos")
    print(f"d) Média de idade dos homens: {media_homens:.1f} anos")
    print(f"e) Mulheres com mais de 20 anos: {mulheres_maiores_20}")
    print()