"""Testes funcionais End-to-End da Biblioteca Digital."""

import os
import subprocess
import sys
from pathlib import Path


PROJETO = Path(__file__).resolve().parent


def executar_aplicacao(*argumentos, entrada=""):
    """Executa a aplicação em um processo independente."""

    ambiente = os.environ.copy()

    ambiente["PYTHONIOENCODING"] = "utf-8"
    ambiente["PYTHONUTF8"] = "1"
    ambiente["NO_COLOR"] = "1"
    ambiente["COLUMNS"] = "160"

    ambiente.pop("FORCE_COLOR", None)

    return subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8",
            str(PROJETO / "biblioteca.py"),
            *argumentos
        ],
        input=entrada,
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=PROJETO,
        env=ambiente,
        timeout=30
    )


def validar_encerramento(resultado):
    """Verifica o encerramento normal da aplicação."""

    assert resultado.returncode == 0, resultado.stderr
    assert "Traceback" not in resultado.stderr
    assert (
        "Sistema encerrado com sucesso."
        in resultado.stdout
    )


def test_e2e_inicializacao_demo():
    """TF01 - Inicialização demonstrativa."""

    resultado = executar_aplicacao(entrada="00\n")

    validar_encerramento(resultado)

    assert "BIBLIOTECA DIGITAL" in resultado.stdout
    assert "70,0%" in resultado.stdout
    assert "7 disponíveis" in resultado.stdout
    assert "3 emprestados" in resultado.stdout


def test_e2e_inicializacao_vazia():
    """TF02 - Inicialização sem registros."""

    resultado = executar_aplicacao(
        "--vazio", entrada="00\n"
    )

    validar_encerramento(resultado)

    assert "0,0%" in resultado.stdout
    assert "Nenhum livro cadastrado." in resultado.stdout


def test_e2e_documentacao_uso():
    """TF03 - Ajuda da aplicação."""

    resultado = executar_aplicacao("--help")

    assert resultado.returncode == 0
    assert "--vazio" in resultado.stdout
    assert (
        "Sistema de Gerenciamento de Biblioteca"
        in resultado.stdout
    )


def test_e2e_argumento_invalido():
    """TF04 - Rejeição de argumento inválido."""

    resultado = executar_aplicacao(
        "--argumento-invalido"
    )

    assert resultado.returncode == 2
    assert "--argumento-invalido" in resultado.stderr
    assert "Traceback" not in resultado.stderr


def test_e2e_jornada_biblioteca_vazia():
    """TF05 - Jornada completa de gerenciamento."""

    entradas = [
        "01",
        "Python E2E",
        "Autor de Teste",
        "Programação",
        "s",
        "04",
        "Operador de Teste",
        "06",
        "1",
        "1",
        "09",
        "07",
        "1",
        "08",
        "02",
        "1",
        "s",
        "03",
        "00"
    ]

    resultado = executar_aplicacao(
        "--vazio",
        entrada="\n".join(entradas) + "\n"
    )

    validar_encerramento(resultado)

    texto = resultado.stdout

    assert "Livro cadastrado:" in texto
    assert "Usuário cadastrado:" in texto
    assert "Empréstimo registrado." in texto
    assert "Devolução registrada." in texto
    assert "Livro removido:" in texto
    assert "Nenhum livro encontrado." in texto
    assert "100,0%" in texto
    assert "0,0%" in texto


def test_e2e_emprestimo_devolucao():
    """TF06 - Empréstimo e devolução no acervo demo."""

    entradas = [
        "06",
        "1",
        "1",
        "09",
        "07",
        "4",
        "08",
        "00"
    ]

    resultado = executar_aplicacao(
        entrada="\n".join(entradas) + "\n"
    )

    validar_encerramento(resultado)

    texto = resultado.stdout

    assert "Empréstimo registrado." in texto
    assert "Devolução registrada." in texto
    assert "Samara Campbell" in texto
    assert "60,0%" in texto
    assert texto.count("70,0%") >= 2


def test_e2e_metadados_automaticos():
    """TF07 - Cadastro com metadados do acervo."""

    entradas = [
        "01",
        "o andar do bebado",
        "s",
        "s",
        "03",
        "00"
    ]

    resultado = executar_aplicacao(
        entrada="\n".join(entradas) + "\n"
    )

    validar_encerramento(resultado)

    texto = resultado.stdout

    assert "Metadados encontrados no acervo" in texto
    assert "Leonard Mlodinow" in texto
    assert "Livro cadastrado:" in texto
    assert "72,7%" in texto


def test_e2e_cancelamento_cadastro():
    """TF08 - Cancelamento sem alterar o acervo."""

    entradas = [
        "01",
        "O Andar do Bêbado",
        "s",
        "n",
        "00"
    ]

    resultado = executar_aplicacao(
        entrada="\n".join(entradas) + "\n"
    )

    validar_encerramento(resultado)

    texto = resultado.stdout

    assert "Cadastro cancelado." in texto
    assert "Livro cadastrado:" not in texto
    assert texto.count("70,0%") >= 2


def test_e2e_recuperacao_entradas_invalidas():
    """TF09 - Recuperação após erros de entrada."""

    entradas = [
        "99",
        "02",
        "abc",
        "03",
        "00"
    ]

    resultado = executar_aplicacao(
        entrada="\n".join(entradas) + "\n"
    )

    validar_encerramento(resultado)

    texto = resultado.stdout

    assert "Opção inválida." in texto
    assert (
        "Informe um identificador numérico válido."
        in texto
    )
    assert "Acervo completo" in texto


def test_e2e_remocao_livro_emprestado():
    """TF10 - Proteção de livro emprestado."""

    entradas = [
        "02",
        "2",
        "09",
        "00"
    ]

    resultado = executar_aplicacao(
        entrada="\n".join(entradas) + "\n"
    )

    validar_encerramento(resultado)

    texto = resultado.stdout

    assert (
        "Não é permitido remover um livro emprestado."
        in texto
    )
    assert "Livro removido:" not in texto
    assert "O Homem que Calculava" in texto
    assert texto.count("70,0%") >= 2


def test_e2e_pesquisa_normalizada():
    """TF11 - Pesquisa sem distinção de acentos."""

    entradas = [
        "10",
        "VISAO COMPUTACIONAL",
        "00"
    ]

    resultado = executar_aplicacao(
        entrada="\n".join(entradas) + "\n"
    )

    validar_encerramento(resultado)

    texto = resultado.stdout

    assert "Resultados da pesquisa" in texto
    assert "Learning OpenCV 3" in texto
    assert "O Andar do Bêbado" not in texto


def test_e2e_isolamento_sessoes():
    """TF12 - Dados em memória não persistem entre sessões."""

    entradas = [
        "01",
        "Livro Temporario E2E",
        "Autor de Teste",
        "Programação",
        "s",
        "03",
        "00"
    ]

    primeira = executar_aplicacao(
        "--vazio",
        entrada="\n".join(entradas) + "\n"
    )

    validar_encerramento(primeira)

    assert "Livro cadastrado:" in primeira.stdout
    assert "Livro Temporario E2E" in primeira.stdout

    segunda = executar_aplicacao(
        "--vazio",
        entrada="03\n00\n"
    )

    validar_encerramento(segunda)

    assert "Livro Temporario E2E" not in segunda.stdout
    assert "Nenhum livro encontrado." in segunda.stdout