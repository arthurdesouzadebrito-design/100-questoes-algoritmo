def q_35():
    print('=' * 50)
    print('Exercício 35:')
    print('=' * 50)
    
    tipo = input('Tipo (popular/luxo): ').lower()
    dias = int(input('Quantos dias: '))
    km = float(input('Km percorridos: '))
    
    if tipo == 'popular':
        diaria = 90
        if km <= 100:
            preco_km = 0.20
        else:
            preco_km = 0.10
    else:
        diaria = 150
        if km <= 200:
            preco_km = 0.30
        else:
            preco_km = 0.25
    
    total = (dias * diaria) + (km * preco_km)
    
    print(f'Total a pagar: R${total:.2f}')