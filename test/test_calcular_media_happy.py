from boletim.calculos import calcular_media

def test_inteiros():
    assert calcular_media([8, 10]) == 9.0

def test_naoInteiros():
    assert calcular_media([9.5, 4.7]) == 7.1

def test_variasNotas():
    assert calcular_media([9, 10, 10, 5.5, 8, 9, 5.4]) == 8.1

























    

def test_apenasUm():
    assert calcular_media([5]) == 5.0

def test_valoresIguais():
    assert calcular_media([10, 10, 10]) == 10.0

def test_decimaisInteiras():
    assert calcular_media([10, 7.5, 9, 9.5]) == 9.0

def test_apenasZero():
    assert calcular_media([0, 0, 0]) == 0.0
