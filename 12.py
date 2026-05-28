def q_12():
    preco = float(input('valor do produto: R$' ))
    
    desconto = preco * 0.05
    
    preco_final = preco - desconto
    
    print("Preco original: R$", preco)
    print("Desconto de 5%: R$", desconto)
    print("Preco final com desconto: R$", preco_final)