def calcular_preco(valor, percentual_desconto):
    return round(valor * (1 - percentual_desconto / 100), 2)