def calcular_media(*notas):
    if len(notas) < 2:
        raise ValueError("Informe pelo menos duas notas")

    if any(nota < 0 or nota > 10 for nota in notas):
        raise ValueError("Notas devem estar entre 0 e 10")

    return sum(notas) / len(notas)