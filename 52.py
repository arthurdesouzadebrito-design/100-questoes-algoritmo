def q_52():
    
    soma_idades = 0
    maiores_18 = 0
    menores_5 = 0
    maior_idade = 0
    contador = 1
    
    while contador <= 10:
        idade = int(input(f"Digite a idade da {contador}ª pessoa: "))
        
        soma_idades = soma_idades + idade
        
        if idade > 18:
            maiores_18 = maiores_18 + 1
        
        if idade < 5:
            menores_5 = menores_5 + 1
        
        if idade > maior_idade:
            maior_idade = idade
        
        contador = contador + 1
    
    
    media_idade = soma_idades / 10
    
    print(f"a) Media de idade: {media_idade:.1f} anos")
    print(f"b) Pessoas com mais de 18 anos: {maiores_18}")
    print(f"c) Pessoas com menos de 5 anos: {menores_5}")
    print(f"d) Maior idade: {maior_idade}")
    print()