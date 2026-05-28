def q_25():
    a = float(input("Lado A: "))
    b = float(input("Lado B: "))
    c = float(input("Lado C: "))
    if a < b + c and b < a + c and c < a + b:
            print("É possível formar um TRIÂNGULO!")
    else:
            print("NÃO é possível formar um triângulo.")