def q_14():
    km = float(input("Km percorridos: "))
    dias = int(input("Dias alugados: "))
    total = (dias * 90) + (km * 0.20)
    print(f"Total a pagar: R${total:.2f}")