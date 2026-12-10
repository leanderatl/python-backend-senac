# SENAC - Desenvolvimento Web Back-End

## Modulo 4 - Laboratorio 01: Tipos de Testes

**Autor:** Leandro Martins Carneiro

**Data:** 10/12/2026

**Status:** Desenvolvimento e testes concluidos.

## 1. Objetivo

Desenvolver um modulo matematico em Python e aplicar
testes unitarios automatizados utilizando o framework
Pytest, conforme o conteudo didatico do SENAC.

## 2. Tecnologias utilizadas

- Python 3.12.7
- Pytest 9.2.0
- Windows PowerShell
- Git
- GitHub

## 3. Funcionalidades

O modulo principal implementa tres operacoes matematicas:

- soma(a, b)
- multiplicacao(a, b)
- divisao(a, b)

## 4. Estrutura do projeto

    tipos_de_testes/
    |-- meu_modulo.py
    |-- README.md
    |-- requirements.txt
    |-- .gitignore
    |-- test/
        |-- test_meu_modulo.py

## 5. Instalacao das dependencias

    py -3.12 -m pip install -r requirements.txt

## 6. Descoberta dos testes

    py -3.12 -m pytest --collect-only -v

## 7. Execucao dos testes

    py -3.12 -m pytest -v

## 8. Matriz de testes

| ID | Operacao | Resultado esperado |
|---|---|---|
| CT01 | soma(1, 2) | 3 |
| CT02 | soma(2, 2) | 4 |
| CT03 | soma(-1, 1) | 0 |
| CT04 | soma(0, 0) | 0 |
| CT05 | soma(2.5, 2.5) | 5 |
| CT06 | multiplicacao(2, 3) | 6 |
| CT07 | multiplicacao(-2, 3) | -6 |
| CT08 | multiplicacao(5, 0) | 0 |
| CT09 | multiplicacao(2.5, 2) | 5 |
| CT10 | divisao(10, 2) | 5 |
| CT11 | divisao(-10, 2) | -5 |
| CT12 | divisao(0, 5) | 0 |
| CT13 | divisao(5, 2) | 2.5 |
| CT14 | divisao(10, 0) | ZeroDivisionError |

## 9. Simulacao intencional de falha

Durante o laboratorio, foi executada propositalmente
uma verificacao com resultado esperado incorreto:

    assert soma(2, 2) == 3

O Pytest identificou a divergencia:

    AssertionError: assert 4 == 3

O experimento retornou Exit Code 1.

Posteriormente, o teste foi corrigido:

    assert soma(2, 2) == 4

A reexecucao dos testes foi aprovada.

## 10. Teste de excecoes

Foi implementado um teste de divisao por zero:

    def test_divisao_por_zero():
        with pytest.raises(ZeroDivisionError):
            divisao(10, 0)

O objetivo e verificar se a excecao esperada ocorre.

## 11. Resultados

- Funcoes matematicas: 3
- Funcoes de teste: 4
- Verificacoes funcionais: 14
- Testes aprovados: 4
- Testes reprovados na versao final: 0
- Taxa de aprovacao: 100%
- Exit Code esperado: 0

## 12. Metodologia de desenvolvimento

O laboratorio foi desenvolvido utilizando checkpoints
de validacao:

- DRS: Deu Resultado Esperado.
- NDRS: Nao Deu Resultado Esperado.

Cada etapa foi validada antes do desenvolvimento
da etapa seguinte.

## 13. Limitacoes

- Projeto de finalidade academica.
- Nao possui interface grafica.
- Nao possui validacao explicita de tipos.
- Nao possui testes de integracao ou de sistema.
- Nao possui medicao automatizada de cobertura.
- Algumas verificacoes compartilham a mesma funcao de teste.

## 14. Conclusao

O laboratorio demonstrou a aplicacao de testes unitarios,
identificacao de falhas, correcao de resultados esperados,
reexecucao de testes e validacao de excecoes utilizando
Python e Pytest.

Projeto desenvolvido durante o curso de Desenvolvimento
Web Back-End do SENAC.
