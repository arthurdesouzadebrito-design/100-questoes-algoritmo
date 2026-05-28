def q_100():
    def situacao(media):
        if media < 5:
            return "REPROVADO"
        elif media < 7:
            return "RECUPERAÇÃO"
        else:
            return "APROVADO"
    
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    m = (n1 + n2) / 2
    print(f"Média: {m:.1f}")
    print(f"Situação: {situacao(m)}")