def q_97():
    def maior(a, b, c):
        if a > b and a > c:
            return a
        elif b > c:
            return b
        else:
            return c
    
    x = float(input("Primeiro: "))
    y = float(input("Segundo: "))
    z = float(input("Terceiro: "))
    print(f"Maior: {maior(x, y, z)}")