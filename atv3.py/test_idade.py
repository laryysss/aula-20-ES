from idade import maior_de_idade

def test_idade_17():
    assert maior_de_idade(17) == False

def test_idade_18():
    assert maior_de_idade(18) == True

def test_idade_19():
    assert maior_de_idade(19) == True

def test_idade_zero():
    assert maior_de_idade(0) == False

def test_idade_negativa():
    assert maior_de_idade(-5) == False