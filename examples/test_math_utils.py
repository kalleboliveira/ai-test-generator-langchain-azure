import pytest
from math_utils import soma, subtracao, divisao

def test_soma_sucesso():
    assert soma(2, 3) == 5
    assert soma(-1, 1) == 0
    assert soma(0, 0) == 0

def test_subtracao_sucesso():
    assert subtracao(5, 3) == 2
    assert subtracao(0, 5) == -5
    assert subtracao(-3, -2) == -1

def test_divisao_sucesso():
    assert divisao(6, 3) == 2
    assert divisao(5, 2) == 2.5
    assert divisao(-6, 3) == -2

def test_divisao_erro_divisao_por_zero():
    with pytest.raises(ValueError, match="Divisão por zero não permitida"):
        divisao(5, 0)