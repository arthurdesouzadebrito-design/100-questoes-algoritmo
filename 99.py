def q_99():
    def potencia(base, exp):
        resultado = 1
        for i in range(exp):
            resultado = resultado * base
        return resultado
    
    b = float(input("Base: "))
    e = int(input("Expoente: "))
    print(f"Resultado: {potencia(b, e)}")
