def q_98():
    def super_somador(a, b):
        soma = 0
        for i in range(min(a, b), max(a, b) + 1):
            soma += i
        return soma
    
    n1 = int(input("Primeiro: "))
    n2 = int(input("Segundo: "))
    print(f"Soma: {super_somador(n1, n2)}")
    
