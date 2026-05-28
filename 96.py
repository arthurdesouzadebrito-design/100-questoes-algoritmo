def q_96():
    def media(n1, n2):
        return (n1 + n2) / 2
    
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    m = media(n1, n2)
    print(f"Média: {m:.1f}")