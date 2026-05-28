def q_94():
    ini = int(input("Início: "))
    fim = int(input("Fim: "))
    
    def somador_func(a, b):
        """CONCEITO: return → retorna o resultado para quem chamou a função."""
        return a + b
    def somador_proc(a, b):
        """CONCEITO: procedimento → executa uma ação, mas não retorna valor."""
        print(f"A soma de {a} + {b} é: {a + b}")