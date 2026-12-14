"""Suíte de testes do Sistema de Gerenciamento de Biblioteca.

Projeto Final Integrador - SENAC
Testes unitários, integração e regressão.
"""

import pytest

from io import StringIO
from unittest.mock import patch

from rich.console import Console

from biblioteca import (
    Biblioteca,
    criar_biblioteca,
    InterfaceBiblioteca,
    TEMA_BIBLIOTECA
)


# ============================================
# FIXTURES
# ============================================

@pytest.fixture
def biblioteca_vazia():
    """Cria uma biblioteca sem dados demonstrativos."""
    return criar_biblioteca(demonstracao=False)


@pytest.fixture
def biblioteca_demo():
    """Cria uma biblioteca com dados demonstrativos."""
    return criar_biblioteca(demonstracao=True)


# ============================================
# TESTES UNITÁRIOS - INICIALIZAÇÃO
# ============================================

def test_instancia_biblioteca(biblioteca_vazia):
    """Verifica o tipo da instância criada."""
    assert isinstance(biblioteca_vazia, Biblioteca)


def test_biblioteca_vazia_sem_livros(biblioteca_vazia):
    """Verifica a ausência de livros."""
    assert biblioteca_vazia.listar_livros() == []


def test_biblioteca_vazia_sem_usuarios(biblioteca_vazia):
    """Verifica a ausência de usuários."""
    assert biblioteca_vazia.listar_usuarios() == []


def test_biblioteca_vazia_sem_emprestimos(biblioteca_vazia):
    """Verifica a ausência de empréstimos."""
    assert biblioteca_vazia.listar_emprestimos() == []


def test_isolamento_das_instancias(biblioteca_vazia):
    """Verifica que instâncias não compartilham registros."""

    outra_biblioteca = criar_biblioteca(
        demonstracao=False
    )

    biblioteca_vazia.adicionar_livro(
        "Livro de Teste",
        "Autor de Teste",
        "Tecnologia"
    )

    assert len(biblioteca_vazia.listar_livros()) == 1
    assert outra_biblioteca.listar_livros() == []


# ============================================
# TESTES UNITÁRIOS - LIVROS
# ============================================

def test_cadastro_livro_valido(biblioteca_vazia):
    livro = biblioteca_vazia.adicionar_livro(
        "Python", "Autor", "Programação"
    )

    assert livro["id"] == 1
    assert livro["titulo"] == "Python"
    assert livro["autor"] == "Autor"
    assert livro["categoria"] == "Programação"
    assert livro["disponivel"] is True


@pytest.mark.parametrize("titulo", ["", "   ", None])
def test_titulo_invalido(biblioteca_vazia, titulo):
    with pytest.raises(ValueError):
        biblioteca_vazia.adicionar_livro(
            titulo, "Autor", "Tecnologia"
        )

    assert biblioteca_vazia.listar_livros() == []


def test_autor_obrigatorio(biblioteca_vazia):
    with pytest.raises(ValueError):
        biblioteca_vazia.adicionar_livro(
            "Python", "", "Tecnologia"
        )


def test_categoria_obrigatoria(biblioteca_vazia):
    with pytest.raises(ValueError):
        biblioteca_vazia.adicionar_livro(
            "Python", "Autor", ""
        )


def test_buscar_livro_existente(biblioteca_demo):
    livro = biblioteca_demo.buscar_livro(1)

    assert livro["id"] == 1
    assert livro["titulo"] == "O Andar do Bêbado"


def test_buscar_livro_inexistente(biblioteca_demo):
    with pytest.raises(ValueError):
        biblioteca_demo.buscar_livro(999)


def test_remover_livro_disponivel(biblioteca_demo):
    biblioteca_demo.remover_livro(1)

    assert len(biblioteca_demo.listar_livros()) == 9

    with pytest.raises(ValueError):
        biblioteca_demo.buscar_livro(1)


def test_id_livro_nao_reutilizado(biblioteca_demo):
    biblioteca_demo.remover_livro(1)

    livro = biblioteca_demo.adicionar_livro(
        "Novo livro", "Autor", "Tecnologia"
    )

    assert livro["id"] == 11


def test_protecao_copia_livro(biblioteca_demo):
    livro = biblioteca_demo.buscar_livro(1)
    livro["titulo"] = "Alterado"

    assert biblioteca_demo.buscar_livro(1)["titulo"] == (
        "O Andar do Bêbado"
    )


def test_protecao_lista_livros(biblioteca_demo):
    livros = biblioteca_demo.listar_livros()
    livros.clear()

    assert len(biblioteca_demo.listar_livros()) == 10


# ============================================
# TESTES UNITÁRIOS - USUÁRIOS
# ============================================

def test_cadastro_usuario_valido(biblioteca_vazia):
    usuario = biblioteca_vazia.registrar_usuario(
        "Usuário de Teste"
    )

    assert usuario["id"] == 1
    assert usuario["nome"] == "Usuário de Teste"


@pytest.mark.parametrize("nome", ["", "   ", None])
def test_nome_usuario_invalido(biblioteca_vazia, nome):
    with pytest.raises(ValueError):
        biblioteca_vazia.registrar_usuario(nome)

    assert biblioteca_vazia.listar_usuarios() == []


def test_normalizacao_nome_usuario(biblioteca_vazia):
    usuario = biblioteca_vazia.registrar_usuario(
        "  Maria Silva  "
    )

    assert usuario["nome"] == "Maria Silva"


def test_usuarios_homonimos(biblioteca_vazia):
    primeiro = biblioteca_vazia.registrar_usuario("Maria")
    segundo = biblioteca_vazia.registrar_usuario("Maria")

    assert primeiro["nome"] == segundo["nome"]
    assert primeiro["id"] != segundo["id"]


def test_usuario_inexistente(biblioteca_demo):
    with pytest.raises(ValueError):
        biblioteca_demo.buscar_usuario(999)


def test_protecao_copia_usuario(biblioteca_demo):
    usuario = biblioteca_demo.buscar_usuario(1)
    usuario["nome"] = "Alterado"

    assert biblioteca_demo.buscar_usuario(1)["nome"] == (
        "Samara Campbell"
    )


# ============================================
# TESTES UNITÁRIOS - EMPRÉSTIMOS E DEVOLUÇÕES
# ============================================

def test_registrar_emprestimo_valido(biblioteca_demo):
    emprestimo = biblioteca_demo.registrar_emprestimo(1, 4)

    assert emprestimo["id"] == 4
    assert emprestimo["livro_id"] == 1
    assert emprestimo["usuario_id"] == 4
    assert emprestimo["status"] == "ativo"


def test_emprestimo_livro_indisponivel(biblioteca_demo):
    with pytest.raises(ValueError):
        biblioteca_demo.registrar_emprestimo(2, 4)


def test_emprestimo_usuario_inexistente(biblioteca_demo):
    with pytest.raises(ValueError):
        biblioteca_demo.registrar_emprestimo(1, 999)


def test_emprestimo_livro_inexistente(biblioteca_demo):
    with pytest.raises(ValueError):
        biblioteca_demo.registrar_emprestimo(999, 1)


def test_remocao_livro_emprestado(biblioteca_demo):
    with pytest.raises(ValueError):
        biblioteca_demo.remover_livro(2)


def test_devolucao_valida(biblioteca_demo):
    devolucao = biblioteca_demo.registrar_devolucao(1)

    assert devolucao["status"] == "devolvido"


def test_devolucao_duplicada(biblioteca_demo):
    biblioteca_demo.registrar_devolucao(1)

    with pytest.raises(ValueError):
        biblioteca_demo.registrar_devolucao(1)


def test_devolucao_inexistente(biblioteca_demo):
    with pytest.raises(ValueError):
        biblioteca_demo.registrar_devolucao(999)


def test_consultar_emprestimos_usuario(biblioteca_demo):
    emprestimos = biblioteca_demo.consultar_emprestimos_usuario(
        1, somente_ativos=True
    )

    assert len(emprestimos) == 1
    assert emprestimos[0]["livro_id"] == 2


def test_protecao_copia_emprestimo(biblioteca_demo):
    emprestimo = biblioteca_demo.buscar_emprestimo(1)
    emprestimo["status"] = "alterado"

    assert biblioteca_demo.buscar_emprestimo(1)["status"] == (
        "ativo"
    )


# ============================================
# TESTES UNITÁRIOS - PESQUISA
# ============================================

@pytest.mark.parametrize(
    "termo, ids_esperados",
    [
        ("OpenCV", [8]),
        ("Malba Tahan", [2]),
        ("Cibersegurança", [9]),
        ("visao computacional", [8]),
        ("COMPUTACIONAL", [8, 10]),
        ("Astronomia", [])
    ]
)
def test_pesquisa_livros(
    biblioteca_demo, termo, ids_esperados
):
    resultados = biblioteca_demo.pesquisar_livros(termo)

    assert sorted(
        livro["id"] for livro in resultados
    ) == ids_esperados


# ============================================
# FIXTURES - INTERFACE RICH
# ============================================

@pytest.fixture
def interface_demo(biblioteca_demo):
    """Prepara a interface com dados demonstrativos."""

    saida = StringIO()

    console = Console(
        file=saida,
        width=160,
        theme=TEMA_BIBLIOTECA,
        force_terminal=False,
        color_system=None
    )

    interface = InterfaceBiblioteca(
        biblioteca_demo,
        console=console
    )

    return interface, saida


@pytest.fixture
def interface_vazia(biblioteca_vazia):
    """Prepara a interface sem dados demonstrativos."""

    saida = StringIO()

    console = Console(
        file=saida,
        width=160,
        theme=TEMA_BIBLIOTECA,
        force_terminal=False,
        color_system=None
    )

    interface = InterfaceBiblioteca(
        biblioteca_vazia,
        console=console
    )

    return interface, saida


# ============================================
# TESTES DE INTEGRAÇÃO - INTERFACE RICH
# ============================================

def test_interface_instancia(interface_demo):
    interface, _ = interface_demo

    assert isinstance(interface, InterfaceBiblioteca)
    assert isinstance(interface.biblioteca, Biblioteca)
    assert isinstance(interface.console, Console)


def test_interface_indicadores_demo(interface_demo):
    interface, _ = interface_demo

    indicadores = interface.obter_indicadores()

    assert indicadores["total"] == 10
    assert indicadores["usuarios"] == 5
    assert indicadores["disponiveis"] == 7
    assert indicadores["emprestados"] == 3
    assert indicadores["percentual"] == 70.0


def test_interface_indicadores_vazios(interface_vazia):
    interface, _ = interface_vazia

    indicadores = interface.obter_indicadores()

    assert indicadores["total"] == 0
    assert indicadores["usuarios"] == 0
    assert indicadores["disponiveis"] == 0
    assert indicadores["emprestados"] == 0
    assert indicadores["percentual"] == 0


def test_interface_captura_dashboard(interface_demo):
    interface, saida = interface_demo

    interface.exibir_dashboard()

    texto = saida.getvalue()

    assert "70,0%" in texto
    assert "7 disponíveis" in texto
    assert "3 emprestados" in texto


def test_interface_simulacao_entrada(interface_demo):
    interface, _ = interface_demo

    with patch.object(
        interface.console,
        "input",
        return_value="  10  "
    ):
        resultado = interface.solicitar_texto(
            "Selecione uma opção"
        )

    assert resultado == "10"


# ============================================
# TESTES DE INTEGRAÇÃO - REGRAS DE NEGÓCIO
# ============================================

def test_integracao_ciclo_completo(biblioteca_vazia):
    """TI01 - Cadastro, empréstimo e devolução."""

    b = biblioteca_vazia

    livro = b.adicionar_livro(
        "Python", "Autor", "Programação"
    )

    usuario = b.registrar_usuario("Usuário de Teste")

    emprestimo = b.registrar_emprestimo(
        livro["id"], usuario["id"]
    )

    assert b.buscar_livro(livro["id"])["disponivel"] is False
    assert len(b.listar_emprestados()) == 1

    devolucao = b.registrar_devolucao(
        emprestimo["id"]
    )

    assert devolucao["status"] == "devolvido"
    assert b.buscar_livro(livro["id"])["disponivel"] is True
    assert b.listar_emprestados() == []
    assert len(b.listar_emprestimos()) == 1


def test_integracao_disponibilidade(biblioteca_demo):
    """TI02 - Atualização dos indicadores de disponibilidade."""

    b = biblioteca_demo

    assert len(b.listar_disponiveis()) == 7
    assert len(b.listar_emprestados()) == 3

    emprestimo = b.registrar_emprestimo(1, 4)

    assert len(b.listar_disponiveis()) == 6
    assert len(b.listar_emprestados()) == 4

    b.registrar_devolucao(emprestimo["id"])

    assert len(b.listar_disponiveis()) == 7
    assert len(b.listar_emprestados()) == 3


def test_integracao_preservacao_historico(biblioteca_demo):
    """TI03 - Histórico preservado após remoção do livro."""

    b = biblioteca_demo

    original = b.buscar_emprestimo(1)

    b.registrar_devolucao(1)
    b.remover_livro(2)

    historico = b.buscar_emprestimo(1)

    assert historico["status"] == "devolvido"
    assert historico["titulo_livro"] == original["titulo_livro"]
    assert historico["nome_usuario"] == original["nome_usuario"]

    with pytest.raises(ValueError):
        b.buscar_livro(2)


def test_integracao_novo_emprestimo(biblioteca_demo):
    """TI04 - Novo empréstimo após devolução."""

    b = biblioteca_demo

    b.registrar_devolucao(1)

    novo = b.registrar_emprestimo(2, 5)

    assert novo["id"] == 4
    assert novo["usuario_id"] == 5
    assert b.buscar_emprestimo(1)["status"] == "devolvido"
    assert len(b.listar_emprestimos()) == 4
    assert len(b.listar_emprestimos(somente_ativos=True)) == 3


def test_integracao_multiplos_emprestimos(biblioteca_demo):
    """TI05 - Múltiplos empréstimos do mesmo usuário."""

    b = biblioteca_demo

    b.registrar_emprestimo(1, 1)
    b.registrar_emprestimo(4, 1)

    ativos = b.consultar_emprestimos_usuario(
        1, somente_ativos=True
    )

    assert len(ativos) == 3

    assert {
        emprestimo["livro_id"]
        for emprestimo in ativos
    } == {1, 2, 4}


def test_integracao_consistencia_registros(biblioteca_demo):
    """TI06 - Correspondência entre livros e empréstimos."""

    b = biblioteca_demo

    b.registrar_emprestimo(1, 4)
    b.registrar_devolucao(2)

    ativos = b.listar_emprestimos(
        somente_ativos=True
    )

    ids_ativos = [
        emprestimo["livro_id"]
        for emprestimo in ativos
    ]

    ids_emprestados = {
        livro["id"]
        for livro in b.listar_emprestados()
    }

    assert set(ids_ativos) == ids_emprestados
    assert len(ids_ativos) == len(set(ids_ativos))

    assert (
        len(b.listar_disponiveis())
        + len(b.listar_emprestados())
        == len(b.listar_livros())
    )

    for emprestimo in ativos:
        usuario = b.buscar_usuario(
            emprestimo["usuario_id"]
        )
        assert usuario["id"] == emprestimo["usuario_id"]


def test_integracao_operacao_invalida(biblioteca_demo):
    """TI07 - Operação inválida não altera os registros."""

    b = biblioteca_demo

    livros_antes = b.listar_livros()
    usuarios_antes = b.listar_usuarios()
    emprestimos_antes = b.listar_emprestimos()

    with pytest.raises(ValueError):
        b.registrar_emprestimo(1, 999)

    assert b.listar_livros() == livros_antes
    assert b.listar_usuarios() == usuarios_antes
    assert b.listar_emprestimos() == emprestimos_antes


def test_integracao_bloqueio_remocao(biblioteca_demo):
    """TI08 - Livro emprestado não pode ser removido."""

    b = biblioteca_demo

    livros_antes = b.listar_livros()
    emprestimos_antes = b.listar_emprestimos()

    with pytest.raises(ValueError):
        b.remover_livro(2)

    assert b.listar_livros() == livros_antes
    assert b.listar_emprestimos() == emprestimos_antes


def test_integracao_protecao_registros(biblioteca_demo):
    """TI09 - Cópias retornadas não alteram dados internos."""

    b = biblioteca_demo

    livros = b.listar_disponiveis()
    usuarios = b.listar_usuarios()
    emprestimos = b.listar_emprestimos()

    livros[0]["disponivel"] = False
    usuarios[0]["nome"] = "Alterado"
    emprestimos[0]["status"] = "Alterado"

    assert b.buscar_livro(1)["disponivel"] is True
    assert b.buscar_usuario(1)["nome"] == "Samara Campbell"
    assert b.buscar_emprestimo(1)["status"] == "ativo"


def test_integracao_identificadores_invalidos(biblioteca_demo):
    """TI10 - Identificadores inválidos são rejeitados."""

    b = biblioteca_demo

    for identificador in (-1, 0, "1", None, True):

        with pytest.raises(ValueError):
            b.buscar_livro(identificador)

        with pytest.raises(ValueError):
            b.buscar_usuario(identificador)

        with pytest.raises(ValueError):
            b.buscar_emprestimo(identificador)

    assert len(b.listar_livros()) == 10
    assert len(b.listar_usuarios()) == 5
    assert len(b.listar_emprestimos()) == 3


def test_integracao_acervo_demo_duplicado(biblioteca_demo):
    """TI11 - Acervo demonstrativo não pode ser duplicado."""

    b = biblioteca_demo
    antes = b.listar_livros()

    with pytest.raises(ValueError):
        b.carregar_acervo_demo()

    assert b.listar_livros() == antes


def test_integracao_usuarios_demo_duplicados(biblioteca_demo):
    """TI12 - Usuários demonstrativos não são duplicados."""

    b = biblioteca_demo
    antes = b.listar_usuarios()

    with pytest.raises(ValueError):
        b.carregar_usuarios_demo()

    assert b.listar_usuarios() == antes


def test_integracao_emprestimos_demo_duplicados(biblioteca_demo):
    """TI13 - Empréstimos demonstrativos não são duplicados."""

    b = biblioteca_demo
    antes = b.listar_emprestimos()

    with pytest.raises(ValueError):
        b.carregar_emprestimos_demo()

    assert b.listar_emprestimos() == antes


def test_integracao_demo_sem_usuarios(biblioteca_vazia):
    """TI14 - Carga incompleta não gera empréstimos."""

    b = biblioteca_vazia

    b.carregar_acervo_demo()

    with pytest.raises(ValueError):
        b.carregar_emprestimos_demo()

    assert b.listar_emprestimos() == []
    assert len(b.listar_disponiveis()) == 10
    assert b.listar_emprestados() == []


# ============================================
# TESTES DE INTEGRAÇÃO - RICH CLI
# ============================================

def test_rich_cabecalho(interface_demo):
    """TIR01 - Renderização do cabeçalho."""

    i, saida = interface_demo

    i.exibir_cabecalho()

    assert "BIBLIOTECA DIGITAL" in saida.getvalue()
    assert "SENAC" in saida.getvalue()


def test_rich_menu(interface_demo):
    """TIR02 - Renderização das opções do menu."""

    i, saida = interface_demo

    i.exibir_menu()

    texto = saida.getvalue()

    assert "Adicionar livro" in texto
    assert "Encerrar sistema" in texto


def test_rich_dashboard_vazio(interface_vazia):
    """TIR03 - Indicadores sem registros."""

    i, saida = interface_vazia

    i.exibir_dashboard()

    assert "0,0%" in saida.getvalue()
    assert "Nenhum livro cadastrado." in saida.getvalue()


def test_rich_listar_acervo(interface_demo):
    """TIR04 - Listagem completa do acervo."""

    i, saida = interface_demo

    i.operacao_listar_acervo()

    texto = saida.getvalue()

    assert "Acervo completo" in texto
    assert "O Andar do Bêbado" in texto
    assert "Learning OpenCV 3" in texto


def test_rich_listar_acervo_vazio(interface_vazia):
    """TIR05 - Tratamento de acervo vazio."""

    i, saida = interface_vazia

    i.operacao_listar_acervo()

    assert "Nenhum livro encontrado." in saida.getvalue()


def test_rich_listar_usuarios(interface_demo):
    """TIR06 - Usuários e empréstimos associados."""

    i, saida = interface_demo

    i.exibir_usuarios()

    texto = saida.getvalue()

    assert "Samara Campbell" in texto
    assert "O Homem que Calculava" in texto
    assert "Gabriel Santos" in texto


def test_rich_listar_usuarios_vazio(interface_vazia):
    """TIR07 - Ausência de usuários."""

    i, saida = interface_vazia

    i.exibir_usuarios()

    assert "Nenhum usuário cadastrado." in saida.getvalue()


def test_rich_listar_emprestimos(interface_demo):
    """TIR08 - Exibição dos empréstimos ativos."""

    i, saida = interface_demo

    i.exibir_emprestimos()

    texto = saida.getvalue()

    assert "Samara Campbell" in texto
    assert "O Homem que Calculava" in texto
    assert "Learning OpenCV 3" in texto


def test_rich_listar_emprestimos_vazio(interface_vazia):
    """TIR09 - Ausência de empréstimos ativos."""

    i, saida = interface_vazia

    i.exibir_emprestimos()

    assert "Nenhum empréstimo ativo." in saida.getvalue()


def test_rich_cadastro_manual(interface_demo):
    """TIR10 - Cadastro manual pela interface."""

    i, saida = interface_demo
    b = i.biblioteca

    with patch.object(
        i.console,
        "input",
        side_effect=[
            "Python para Testes",
            "Autor de Teste",
            "Programação",
            "s"
        ]
    ):
        i.operacao_adicionar_livro()

    livro = b.buscar_livro(11)

    assert livro["titulo"] == "Python para Testes"
    assert livro["autor"] == "Autor de Teste"
    assert livro["categoria"] == "Programação"
    assert livro["disponivel"] is True

    assert len(b.listar_livros()) == 11
    assert "Livro cadastrado:" in saida.getvalue()


def test_rich_remocao_confirmada(interface_demo):
    """TIR11 - Remoção confirmada pelo operador."""

    i, saida = interface_demo
    b = i.biblioteca

    with patch.object(
        i.console,
        "input",
        side_effect=["1", "s"]
    ):
        i.operacao_remover_livro()

    assert len(b.listar_livros()) == 9

    with pytest.raises(ValueError):
        b.buscar_livro(1)

    assert "Livro removido:" in saida.getvalue()


def test_rich_remocao_cancelada(interface_demo):
    """TIR12 - Cancelamento preserva o acervo."""

    i, saida = interface_demo
    b = i.biblioteca

    antes = b.listar_livros()

    with patch.object(
        i.console,
        "input",
        side_effect=["1", "n"]
    ):
        i.operacao_remover_livro()

    assert b.listar_livros() == antes
    assert "Operação cancelada." in saida.getvalue()


def test_rich_cadastro_usuario(interface_demo):
    """TIR13 - Cadastro de usuário pela interface."""

    i, saida = interface_demo
    b = i.biblioteca

    with patch.object(
        i.console,
        "input",
        return_value="Rotile Batista"
    ):
        i.operacao_registrar_usuario()

    assert b.buscar_usuario(6)["nome"] == "Rotile Batista"
    assert len(b.listar_usuarios()) == 6
    assert "Usuário cadastrado:" in saida.getvalue()


def test_rich_registro_emprestimo(interface_demo):
    """TIR14 - Empréstimo pela interface."""

    i, saida = interface_demo
    b = i.biblioteca

    with patch.object(
        i.console,
        "input",
        side_effect=["1", "4"]
    ):
        i.operacao_registrar_emprestimo()

    emprestimo = b.buscar_emprestimo(4)

    assert emprestimo["livro_id"] == 1
    assert emprestimo["usuario_id"] == 4
    assert emprestimo["status"] == "ativo"

    assert b.buscar_livro(1)["disponivel"] is False
    assert len(b.listar_disponiveis()) == 6
    assert "Empréstimo registrado." in saida.getvalue()


def test_rich_registro_devolucao(interface_demo):
    """TIR15 - Devolução pela interface."""

    i, saida = interface_demo
    b = i.biblioteca

    with patch.object(
        i.console,
        "input",
        return_value="1"
    ):
        i.operacao_registrar_devolucao()

    assert b.buscar_emprestimo(1)["status"] == "devolvido"
    assert b.buscar_livro(2)["disponivel"] is True
    assert len(b.listar_disponiveis()) == 8

    assert "Devolução registrada." in saida.getvalue()


def test_rich_consulta_disponiveis(interface_demo):
    """TIR16 - Consulta de livros disponíveis."""

    i, saida = interface_demo

    i.operacao_listar_disponiveis()

    texto = saida.getvalue()

    assert "Livros disponíveis" in texto
    assert "O Andar do Bêbado" in texto
    assert "O Homem que Calculava" not in texto


def test_rich_consulta_emprestados(interface_demo):
    """TIR17 - Consulta de livros emprestados."""

    i, saida = interface_demo

    i.operacao_listar_emprestados()

    texto = saida.getvalue()

    assert "Livros emprestados" in texto
    assert "O Homem que Calculava" in texto
    assert "Samara Campbell" in texto
    assert "O Andar do Bêbado" not in texto


def test_rich_pesquisa(interface_demo):
    """TIR18 - Pesquisa integrada ao acervo."""

    i, saida = interface_demo

    with patch.object(
        i.console,
        "input",
        return_value="visao computacional"
    ):
        i.operacao_pesquisar_livros()

    texto = saida.getvalue()

    assert "Resultados da pesquisa" in texto
    assert "Learning OpenCV 3" in texto
    assert "O Andar do Bêbado" not in texto


def test_rich_navegacao_menu(interface_demo):
    """TIR19 - Navegação e encerramento do sistema."""

    i, saida = interface_demo

    with patch.object(
        i.console,
        "input",
        side_effect=["03", "05", "08", "09", "00"]
    ):
        i.executar()

    texto = saida.getvalue()

    assert "Acervo completo" in texto
    assert "Samara Campbell" in texto
    assert "Livros disponíveis" in texto
    assert "Livros emprestados" in texto
    assert "Sistema encerrado com sucesso." in texto


def test_rich_indicadores_dinamicos(interface_demo):
    """TIR20 - Dashboard acompanha alterações do acervo."""

    i, _ = interface_demo
    b = i.biblioteca

    inicial = i.obter_indicadores()

    assert inicial["percentual"] == 70.0

    emprestimo = b.registrar_emprestimo(1, 4)

    atualizado = i.obter_indicadores()

    assert atualizado["disponiveis"] == 6
    assert atualizado["emprestados"] == 4
    assert atualizado["percentual"] == 60.0

    b.registrar_devolucao(emprestimo["id"])

    final = i.obter_indicadores()

    assert final == inicial


# ============================================
# TESTES - METADADOS AUTOMÁTICOS
# ============================================

def test_metadados_titulo_conhecido(interface_demo):
    i, _ = interface_demo

    resultados = i.consultar_metadados_locais(
        "O Andar do Bêbado"
    )

    assert len(resultados) == 1
    assert resultados[0]["autor"] == "Leonard Mlodinow"
    assert resultados[0]["categoria"] == "Estatística"


def test_metadados_normalizacao(interface_demo):
    i, _ = interface_demo

    resultados = i.consultar_metadados_locais(
        "  O ANDAR DO BEBADO  "
    )

    assert len(resultados) == 1
    assert resultados[0]["id"] == 1


def test_metadados_titulo_desconhecido(interface_demo):
    i, _ = interface_demo

    assert i.consultar_metadados_locais(
        "Livro inexistente no acervo"
    ) == []


def test_metadados_sem_duplicidade(interface_demo):
    i, _ = interface_demo

    i.biblioteca.adicionar_livro(
        "O Andar do Bêbado",
        "Leonard Mlodinow",
        "Estatística"
    )

    resultados = i.consultar_metadados_locais(
        "O Andar do Bêbado"
    )

    assert len(resultados) == 1


def test_metadados_aceitos(interface_demo):
    i, saida = interface_demo

    with patch.object(
        i.console,
        "input",
        side_effect=["o andar do bebado", "s", "s"]
    ):
        i.operacao_adicionar_livro()

    livro = i.biblioteca.buscar_livro(11)

    assert livro["titulo"] == "O Andar do Bêbado"
    assert livro["autor"] == "Leonard Mlodinow"
    assert livro["categoria"] == "Estatística"
    assert "Livro cadastrado:" in saida.getvalue()


def test_metadados_editados(interface_demo):
    i, _ = interface_demo

    with patch.object(
        i.console,
        "input",
        side_effect=[
            "O Andar do Bêbado",
            "n",
            "Leonard Mlodinow",
            "Probabilidade e Estatística",
            "s"
        ]
    ):
        i.operacao_adicionar_livro()

    livro = i.biblioteca.buscar_livro(11)

    assert livro["autor"] == "Leonard Mlodinow"
    assert livro["categoria"] == (
        "Probabilidade e Estatística"
    )


def test_metadados_cancelamento(interface_demo):
    i, saida = interface_demo
    antes = i.biblioteca.listar_livros()

    with patch.object(
        i.console,
        "input",
        side_effect=["O Andar do Bêbado", "s", "n"]
    ):
        i.operacao_adicionar_livro()

    assert i.biblioteca.listar_livros() == antes
    assert "Cadastro cancelado." in saida.getvalue()


def test_metadados_referencias_distintas(interface_demo):
    i, _ = interface_demo
    b = i.biblioteca

    referencia = b.adicionar_livro(
        "O Andar do Bêbado",
        "Leonard Mlodinow",
        "Probabilidade e Estatística"
    )

    resultados = i.consultar_metadados_locais(
        "O Andar do Bêbado"
    )

    assert len(resultados) == 2

    with patch.object(
        i.console,
        "input",
        side_effect=[
            "O Andar do Bêbado",
            str(referencia["id"]),
            "s",
            "s"
        ]
    ):
        i.operacao_adicionar_livro()

    novo = b.buscar_livro(12)

    assert novo["categoria"] == (
        "Probabilidade e Estatística"
    )


# ============================================
# TESTES - IDENTIFICADORES
# ============================================

def test_rich_id_valido(interface_demo):
    i, _ = interface_demo

    with patch.object(
        i.console, "input", return_value="001"
    ):
        assert i.solicitar_id("ID do livro") == 1


def test_rich_id_nao_numerico(interface_demo):
    i, _ = interface_demo

    with patch.object(
        i.console, "input", return_value="abc"
    ):
        with pytest.raises(ValueError):
            i.solicitar_id("ID do livro")


def test_rich_id_negativo(interface_demo):
    i, _ = interface_demo

    with patch.object(
        i.console, "input", return_value="-1"
    ):
        with pytest.raises(ValueError):
            i.solicitar_id("ID do livro")


# ============================================
# TESTES - CONFIRMAÇÕES
# ============================================

@pytest.mark.parametrize(
    "entrada, padrao, esperado",
    [
        ("s", False, True),
        ("n", True, False),
        ("", True, True),
        ("", False, False)
    ]
)
def test_rich_confirmacoes(
    interface_demo, entrada, padrao, esperado
):
    i, _ = interface_demo

    with patch.object(
        i.console, "input", return_value=entrada
    ):
        resultado = i.confirmar_acao(
            "Confirmar operação?",
            padrao=padrao
        )

    assert resultado is esperado


# ============================================
# TESTES - RESTRIÇÕES OPERACIONAIS
# ============================================

def test_rich_remover_acervo_vazio(interface_vazia):
    i, saida = interface_vazia

    i.operacao_remover_livro()

    assert i.biblioteca.listar_livros() == []
    assert "Nenhum livro encontrado." in saida.getvalue()


def test_rich_remover_livro_emprestado(interface_demo):
    i, _ = interface_demo
    antes = i.biblioteca.listar_livros()

    with patch.object(
        i.console, "input", return_value="2"
    ):
        with pytest.raises(ValueError):
            i.operacao_remover_livro()

    assert i.biblioteca.listar_livros() == antes


def test_rich_emprestimo_sem_livros(interface_vazia):
    i, _ = interface_vazia

    i.biblioteca.registrar_usuario("Usuário de Teste")

    with pytest.raises(ValueError):
        i.operacao_registrar_emprestimo()

    assert i.biblioteca.listar_emprestimos() == []


def test_rich_emprestimo_sem_usuarios(interface_vazia):
    i, _ = interface_vazia

    i.biblioteca.adicionar_livro(
        "Python", "Autor", "Programação"
    )

    with pytest.raises(ValueError):
        i.operacao_registrar_emprestimo()

    assert i.biblioteca.listar_emprestimos() == []
    assert len(i.biblioteca.listar_disponiveis()) == 1


# ============================================
# TESTES - RECUPERAÇÃO E ENCERRAMENTO
# ============================================

def test_rich_menu_recuperacao_erro(interface_demo):
    i, saida = interface_demo
    antes = i.biblioteca.listar_livros()

    with patch.object(
        i.console,
        "input",
        side_effect=["99", "02", "abc", "03", "00"]
    ):
        i.executar()

    texto = saida.getvalue()

    assert "Opção inválida." in texto
    assert "Informe um identificador numérico válido." in texto
    assert "Acervo completo" in texto
    assert "Sistema encerrado com sucesso." in texto

    assert i.biblioteca.listar_livros() == antes


@pytest.mark.parametrize(
    "interrupcao",
    [KeyboardInterrupt, EOFError]
)
def test_rich_encerramento_seguro(
    interface_demo, interrupcao
):
    i, saida = interface_demo

    with patch.object(
        i.console,
        "input",
        side_effect=interrupcao
    ):
        i.executar()

    assert "Sessão encerrada." in saida.getvalue()
