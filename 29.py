def q_29():
    nome = input("Nome do funcionário: ")
    salario = float(input("Salário atual: R$"))
    anos = int(input("Anos na empresa: "))
    if anos < 3:
            aumento = 0.03
    elif anos < 10:
            aumento = 0.12
    else:
            aumento = 0.20
    novo_salario = salario * (1 + aumento)