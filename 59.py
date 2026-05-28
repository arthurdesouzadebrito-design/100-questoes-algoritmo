def q_59():
    maior_idade = -1
    menor_mulher = float('inf')
    homens = 0
    soma_h = 0
    while True:
            sexo = input("Sexo (M/F): ").upper()
            idade = int(input("Idade: "))
            if idade > maior_idade:
                maior_idade = idade
            if sexo == 'M':
                homens += 1
                soma_h += idade
            else:
                if idade < menor_mulher:
                    menor_mulher = idade
            cont = input("Continuar? (S/N): ").upper()
            if cont != 'S':
                break
    print(f"a) Maior idade: {maior_idade}")
    print(f"b) Homens cadastrados: {homens}")
    print(f"c) Menor idade feminina: {menor_mulher}")
    media_h = soma_h / homens if homens > 0 else 0
    print(f"d) Média de idade dos homens: {media_h:.1f}")
