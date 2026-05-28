def q_34():
    print('=' * 50)
    print('Exercício 34:')
    print('=' * 50)
    
    
    peso = float(input('Peso (kg): '))
    altura = float(input('Altura (m): '))
    
    imc = peso / (altura ** 2)
    
    print(f'IMC: {imc:.1f}')
    
    if imc < 18.5:
        print('Classificação: Abaixo do peso')
    elif imc < 25:
        print('Classificação: Peso ideal')
    elif imc < 30:
        print('Classificação: Sobrepeso')
    elif imc < 40:
        print('Classificação: Obesidade')
    else:
        print('Classificação: Obesidade mórbida')