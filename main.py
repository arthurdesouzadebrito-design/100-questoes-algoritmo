import importlib # ele importa a biblioteca importlib, usado para impotar modulos

while True:
    n = input("\nQual questão testar? (0 para sair): ")
    if n == '0': # isso coloca um zero para parar
        break
    
    try:# ele executa o codigo abaixoq
       
        modulo = importlib.import_module(f"questao_{n}") # importa um modulo com o nome
        getattr(modulo, f"q_{n}")() # ele numera as questoes 
    except Exception:
        print("[!] Questão não encontrada ou erro na execução.")