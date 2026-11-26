import pytest
from media import calcular_media

def test_media_abaixo():
    assert calcular_media(4, 6) == 5

def test_media_igual():
    assert calcular_media(6, 6) == 6

def test_media_acima():
    assert calcular_media(8, 10) == 9

def test_limites():
    assert calcular_media(0, 10) == 5

def test_nota_negativa():
    with pytest.raises(ValueError):
        calcular_media(-1, 5)

def test_nota_acima_de_10():
    with pytest.raises(ValueError):
        calcular_media(11, 5)
