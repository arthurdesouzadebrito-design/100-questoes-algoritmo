def q_28():
    print('=' * 50)
    largura = float(input("Largura do terreno (m): "))
    comprimento = float(input("Comprimento do terreno (m): "))
    area = largura * comprimento
    print(f"Área: {area:.2f} m²")
    if area < 100:
        print("Classificação: TERRENO POPULAR")
    elif area <= 500:
            print("Classificação: TERRENO MASTER")
    else:
            print("Classificação: TERRENO VIP")