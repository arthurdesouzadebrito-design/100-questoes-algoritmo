def q_57():
    print("=" * 50)
    # aaaaaaaaaah
    total_homens = 0
    total_mulheres = 0
    continuar = "S"
    
    while continuar.upper() == "S":
        salario = float(input("Digite o salário do funcionário: R$ "))
        sexo = input("Digite o sexo (M/F): ").upper()
        
        if sexo == "M":
            total_homens = total_homens + salario
        else:
            total_mulheres = total_mulheres + salario
        
        continuar = input("Deseja continuar? (S/N): ")
    
    print(f"Total pago aos homens: R$ {total_homens:.2f}")
    print(f"Total pago às mulheres: R$ {total_mulheres:.2f}")
    print()
