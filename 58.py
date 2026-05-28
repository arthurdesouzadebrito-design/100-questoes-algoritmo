def q_58():
    print("=" * 50)
    
    soma_idades = 0
    contador_alunos = 0
    idade = 0
    
    while idade != 999:
        idade = int(input("Digite a idade do aluno (0 para parar): "))
        if idade != 999:
            soma_idades = soma_idades + idade
            contador_alunos = contador_alunos + 1
    
    if contador_alunos > 0:
        media_idade = soma_idades / contador_alunos
        print(f"Quantidade de alunos: {contador_alunos}")
        print(f"Média de idade: {media_idade:.1f} anos")
    else:
        print("Nenhum aluno foi registrado")
    
    print()