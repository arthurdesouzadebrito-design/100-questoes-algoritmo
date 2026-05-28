def q_30():
    a = float(input("Lado A: "))
    b = float(input("Lado B: "))
    c = float(input("Lado C: "))
    if a < b + c and b < a + c and c < a + b:
       print("TRIÂNGULO VÁLIDO!")
    if a == b == c:
        print("Tipo: EQUILÁTERO (todos os lados iguais)")
    elif a == b or b == c or a == c:
        print("Tipo: ISOSCELES (dois lados iguais)")
    else:
        print("Tipo: ESCALENO (todos os lados diferentes)")
    
    print("NÃO é possível formar um triângulo.")
