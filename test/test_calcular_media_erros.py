import pytest
from boletim.calculos import calcular_media


def test_string():
    with pytest.raises(TypeError):
        calcular_media(["DOIS", "TRES"])

def test_value_menor():
    with pytest.raises(ValueError):
        calcular_media([-5, -4])

def test_value_maior():
    with pytest.raises(ValueError):
        calcular_media([15, 20])

def test_value_sem_lista():
    with pytest.raises(TypeError):
        calcular_media(10, 4)

def test_lista_vazia():
    with pytest.raises(ValueError):
        calcular_media([])

