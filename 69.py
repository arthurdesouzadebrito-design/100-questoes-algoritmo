def q_69():
    
    primeiro_termo = int(input('Primeiro termo: '))
    razao = int(input('Razão: '))
    
    print('Os 10 pimeiros termos da PA são:')
    print(primeiro_termo, end='')
    
    for c in range(1, 10):
        termo = primeiro_termo + c * razao
        print(',', termo, end='')
    
    ultimo_termo = primeiro_termo + 9 * razao
    soma = 10 * (primeiro_termo + ultimo_termo) / 2
    
    print()
    print('Soma dos 10 termos:', soma)