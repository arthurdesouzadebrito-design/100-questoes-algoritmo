def q_16():
    cigarros = int(input("Quantos cigarros por dia? "))
    anos = int(input("Quantos anos fumando? "))
    minutos_perdidos = cigarros * 10 * anos * 365
    dias_perdidos = minutos_perdidos / 60 / 24
    print(f"O FUMANTE! perderá {dias_perdidos:.1f} dias de vida.")