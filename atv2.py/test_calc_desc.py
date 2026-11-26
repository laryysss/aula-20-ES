from calc_desc import calcular_preco

def test_sem_desconto():
    assert calcular_preco(100, 0) == 100

def test_com_desconto():
    assert calcular_preco(100, 10) == 90

def test_desconto_total():
    assert calcular_preco(100, 100) == 0

def test_valor_zero():
    assert calcular_preco(0, 10) == 0
    