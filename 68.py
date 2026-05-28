def q_68():
    mulheres = 0
    homens_100 = 0
    soma_peso_m = 0
    total_mulheres = 0
    maior_h = 0
    for i in range(1, 9):
            sexo = input(f"{i}ª pessoa - Sexo (M/F): ").upper()
            peso = float(input(f"{i}ª pessoa - Peso (kg): "))
    if sexo == 'F':
                mulheres += 1
                soma_peso_m += peso
                total_mulheres += 1
    else:
                if peso > 100:
                    homens_100 += 1
                if peso > maior_h:
                    maior_h = peso
    print(f"a) Mulheres: {mulheres}")
    print(f"b) Homens que pesam mais de 100Kg: {homens_100}")
    media_m = soma_peso_m / total_mulheres if total_mulheres > 0 else 0
    print(f"c) Média de peso das mulheres: {media_m:.2f}kg")
    print(f"d) Maior peso entre homens: {maior_h:.2f}kg")
