"""Suíte de testes do Sistema de Gerenciamento de Biblioteca.

Projeto Final Integrador - SENAC
Testes unitários, integração e regressão.
"""

import pytest

from biblioteca import Biblioteca, criar_biblioteca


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
