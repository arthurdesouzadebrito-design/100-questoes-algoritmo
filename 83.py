def q_83():
    
    
    from random import randint
    
    numeros = []
    for i in range(20):
        num = randint(0, 99)
        numeros.append(num)
    
    print('Antes de ordenar:', numeros)
    
    numeros.sort()
    
    print('Depois de ordenar:', numeros)