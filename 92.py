def q_92():
    n = int(input("Digite um número: "))
    def    par_ou_impar(n):
        """CONCEITO: função que determina se um número é par ou ímpar."""
        if n % 2 == 0:
            return "Par"
        else:
            return "Ímpar"
    
    def contador(inicio, fim, incremento):
        """CONCEITO: procedimento com contagem personalizada."""
        c = inicio
        while c <= fim:
            print(c, end=' >> ')
            c += incremento
        print("FIM")
