def q_13():
    salario_atual = float(input("Digite o salário atual do funcionário: R$ "))
    
    aumento = salario_atual * 0.15
    novo_salario = salario_atual + aumento
    
    print(f"\n Resultado ")
    print(f"Salário atual:   R$ {salario_atual:.2f}")
    print(f"Aumento (15%):   R$ {aumento:.2f}")
    print(f"Novo salário:    R$ {novo_salario:.2f}")