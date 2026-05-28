def q_54():
    
    soma_alturas = 0
    maiores_90kg = 0
    menores_50kg_menores_160 = 0
    maiores_190_maiores_100kg = 0
    contador = 1
    
    while contador <= 7:
        peso = float(input(f"Digite o peso da {contador}ª pessoa (Kg): "))
        altura = float(input(f"Digite a altura da {contador}ª pessoa (m): "))
        
        soma_alturas = soma_alturas + altura
        
        if peso > 90:
            maiores_90kg = maiores_90kg + 1
        
        if peso < 50 and altura < 1.60:
            menores_50kg_menores_160 = menores_50kg_menores_160 + 1
        
        if altura > 1.90 and peso > 100:
            maiores_190_maiores_100kg = maiores_190_maiores_100kg + 1
        
        contador = contador + 1
    
    media_altura = soma_alturas / 7
    
    print(f"a) Média de altura do grupo: {media_altura:.2f}m")
    print(f"b) Pessoas que pesam mais de 90Kg: {maiores_90kg}")
    print(f"c) Pessoas que pesam menos de 50Kg e medem menos de 1.60m: {menores_50kg_menores_160}")
    print(f"d) Pessoas que medem mais de 1.90m e pesam mais de 100Kg: {maiores_190_maiores_100kg}")
    print()