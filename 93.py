def q_93():
    ini = int(input("Início: "))
    fim = int(input("Fim: "))
    inc = int(input("Incremento: "))
    (ini, fim, inc)
    n = int(input("Número para Fibonacci: "))
    def fibonacci_proc(n):
        """CONCEITO: [DESAFIO] procedimento Fibonacci com N termos."""
        a, b = 1, 1
        for _ in range(n):
            print(a, end=' >> ')
            a, b = b, a + b
        print("FIM")