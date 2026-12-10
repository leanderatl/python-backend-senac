# SENAC - Desenvolvimento Web Back-End
# Modulo 4 - Testes automatizados
# Autor: Leandro Martins Carneiro

import pytest
from meu_modulo import soma, multiplicacao, divisao

# Testes da funcao soma
def test_soma():
    assert soma(1, 2) == 3
    assert soma(2, 2) == 4
    assert soma(-1, 1) == 0
    assert soma(0, 0) == 0
    assert soma(2.5, 2.5) == 5

# Testes da funcao multiplicacao
def test_multiplicacao():
    assert multiplicacao(2, 3) == 6
    assert multiplicacao(-2, 3) == -6
    assert multiplicacao(5, 0) == 0
    assert multiplicacao(2.5, 2) == 5

# Testes da funcao divisao
def test_divisao():
    assert divisao(10, 2) == 5
    assert divisao(-10, 2) == -5
    assert divisao(0, 5) == 0
    assert divisao(5, 2) == 2.5

# Teste de excecao: divisao por zero
def test_divisao_por_zero():
    with pytest.raises(ZeroDivisionError):
        divisao(10, 0)
