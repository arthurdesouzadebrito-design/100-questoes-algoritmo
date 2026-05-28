def q_24():
    dist = float(input("Distância a percorrer (Km): "))
    if dist <= 200:
            preco = dist * 0.50
    else:
            preco = dist * 0.45
    print(f"Preço da passagem: R${preco:.2f}")