"""
Sistema de Gerenciamento de Biblioteca.

Instituição: SENAC
Curso: Desenvolvimento Web Back-End
Autor: Leandro Martins Carneiro
Versão planejada: 1.0.0

Módulo responsável pelas regras de negócio da biblioteca.
"""

from copy import deepcopy
from unicodedata import normalize, combining


class Biblioteca:
    """Gerencia os registros e as operações da biblioteca."""

    def __init__(self):
        """Inicializa uma biblioteca sem registros."""
        self.livros = []
        self._proximo_id_livro = 1
        self.usuarios = []
        self._proximo_id_usuario = 1
        self.emprestimos = []
        self._proximo_id_emprestimo = 1

    @staticmethod
    def _validar_texto(valor, campo):
        """Valida e normaliza campos textuais obrigatórios."""
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(
                f"O campo {campo} não pode estar vazio "
                "e deve ser um texto válido."
            )

        return valor.strip()

    @staticmethod
    def _normalizar_texto(texto):
        """Remove diferenças de acentuação e capitalização."""
        texto = normalize("NFD", texto.casefold())

        return "".join(
            caractere
            for caractere in texto
            if not combining(caractere)
        )

    @staticmethod
    def _validar_id(identificador):
        """Valida identificadores numéricos positivos."""
        if type(identificador) is not int or identificador <= 0:
            raise ValueError(
                "O identificador deve ser um número inteiro positivo."
            )

    def adicionar_livro(self, titulo, autor, categoria):
        """RF01: adiciona um livro ao acervo."""

        titulo = self._validar_texto(titulo, "título")
        autor = self._validar_texto(autor, "autor")
        categoria = self._validar_texto(categoria, "categoria")

        livro = {
            "id": self._proximo_id_livro,
            "titulo": titulo,
            "autor": autor,
            "categoria": categoria,
            "disponivel": True,
        }

        self.livros.append(livro)
        self._proximo_id_livro += 1

        return deepcopy(livro)

    def _localizar_livro(self, livro_id):
        """Localiza internamente um livro pelo identificador."""

        self._validar_id(livro_id)

        for livro in self.livros:
            if livro["id"] == livro_id:
                return livro

        raise ValueError(
            f"Livro com identificador {livro_id} não encontrado."
        )

    def buscar_livro(self, livro_id):
        """Retorna uma cópia do registro solicitado."""
        return deepcopy(self._localizar_livro(livro_id))

    def remover_livro(self, livro_id):
        """RF02: remove um livro disponível do acervo."""

        livro = self._localizar_livro(livro_id)

        # RN04: livros emprestados não podem ser removidos.
        if not livro["disponivel"]:
            raise ValueError(
                "Não é permitido remover um livro emprestado."
            )

        self.livros.remove(livro)

        return deepcopy(livro)

    def listar_livros(self):
        """RF03: retorna todos os livros cadastrados."""
        return deepcopy(self.livros)

    def listar_disponiveis(self):
        """RF08: retorna os livros disponíveis para empréstimo."""

        return deepcopy([
            livro
            for livro in self.livros
            if livro["disponivel"]
        ])

    def pesquisar_livros(self, termo):
        """RF10: pesquisa por título, autor ou categoria."""

        termo = self._validar_texto(termo, "pesquisa")
        termo = self._normalizar_texto(termo)

        resultados = []

        for livro in self.livros:
            campos = (
                livro["titulo"],
                livro["autor"],
                livro["categoria"],
            )

            if any(
                termo in self._normalizar_texto(campo)
                for campo in campos
            ):
                resultados.append(livro)

        return deepcopy(resultados)

    def carregar_acervo_demo(self):
        """Carrega os dez livros do cenário de demonstração."""

        if self.livros or self._proximo_id_livro != 1:
            raise ValueError(
                "O acervo de demonstração exige uma biblioteca nova."
            )

        acervo = [
            (
                "O Andar do Bêbado",
                "Leonard Mlodinow",
                "Estatística",
            ),
            (
                "O Homem que Calculava",
                "Malba Tahan",
                "Matemática",
            ),
            (
                "A Droga da Obediência",
                "Pedro Bandeira",
                "Suspense",
            ),
            (
                "O Gato Preto e Outros Contos Extraordinários",
                "Edgar Allan Poe",
                "Literatura",
            ),
            (
                "Estudo de Algoritmos — Soluções em C++",
                "Custódio T. K. Martins e Milton Rodrigues",
                "Programação",
            ),
            (
                "Fundamentals of Data Engineering",
                "Joe Reis e Matt Housley",
                "Engenharia de Dados",
            ),
            (
                "Hands-On Machine Learning",
                "Aurélien Géron",
                "Machine Learning",
            ),
            (
                "Learning OpenCV 3",
                "Adrian Kaehler e Gary Bradski",
                "Visão Computacional",
            ),
            (
                "Practical Malware Analysis",
                "Michael Sikorski e Andrew Honig",
                "Cibersegurança",
            ),
            (
                "The Art of Memory Forensics",
                "Michael Hale Ligh et al.",
                "Forense Computacional",
            ),
        ]

        for titulo, autor, categoria in acervo:
            self.adicionar_livro(titulo, autor, categoria)

        return self.listar_livros()


    def registrar_usuario(self, nome):
        """RF04: registra um novo usuário da biblioteca."""

        nome = self._validar_texto(nome, "nome")

        usuario = {
            "id": self._proximo_id_usuario,
            "nome": nome,
        }

        self.usuarios.append(usuario)
        self._proximo_id_usuario += 1

        return deepcopy(usuario)

    def _localizar_usuario(self, usuario_id):
        """Localiza internamente um usuário pelo identificador."""

        self._validar_id(usuario_id)

        for usuario in self.usuarios:
            if usuario["id"] == usuario_id:
                return usuario

        raise ValueError(
            f"Usuário com identificador {usuario_id} não encontrado."
        )

    def buscar_usuario(self, usuario_id):
        """Retorna uma cópia do usuário solicitado."""

        return deepcopy(
            self._localizar_usuario(usuario_id)
        )

    def listar_usuarios(self):
        """RF05: retorna todos os usuários cadastrados."""

        return deepcopy(self.usuarios)

    def carregar_usuarios_demo(self):
        """Carrega cinco usuários para demonstração."""

        if self.usuarios or self._proximo_id_usuario != 1:
            raise ValueError(
                "A carga de usuários exige uma lista inicial vazia."
            )

        nomes = [
            "Samara Campbell",
            "Mariana Costa",
            "Lucas Ferreira",
            "Beatriz Oliveira",
            "Gabriel Santos",
        ]

        for nome in nomes:
            self.registrar_usuario(nome)

        return self.listar_usuarios()


    def registrar_emprestimo(self, livro_id, usuario_id):
        """RF06: registra o empréstimo de um livro disponível."""

        livro = self._localizar_livro(livro_id)
        usuario = self._localizar_usuario(usuario_id)

        # RN03: somente livros disponíveis podem ser emprestados.
        if not livro["disponivel"]:
            raise ValueError(
                "O livro não está disponível para empréstimo."
            )

        # RN08: impedir empréstimos ativos duplicados.
        if any(
            emprestimo["livro_id"] == livro_id
            and emprestimo["status"] == "ativo"
            for emprestimo in self.emprestimos
        ):
            raise ValueError(
                "O livro já possui um empréstimo ativo."
            )

        emprestimo = {
            "id": self._proximo_id_emprestimo,
            "livro_id": livro["id"],
            "usuario_id": usuario["id"],
            "titulo_livro": livro["titulo"],
            "nome_usuario": usuario["nome"],
            "status": "ativo",
        }

        self.emprestimos.append(emprestimo)

        livro["disponivel"] = False
        self._proximo_id_emprestimo += 1

        return deepcopy(emprestimo)

    def _localizar_emprestimo(self, emprestimo_id):
        """Localiza internamente um empréstimo pelo identificador."""

        self._validar_id(emprestimo_id)

        for emprestimo in self.emprestimos:
            if emprestimo["id"] == emprestimo_id:
                return emprestimo

        raise ValueError(
            f"Empréstimo com identificador {emprestimo_id} "
            "não encontrado."
        )

    def buscar_emprestimo(self, emprestimo_id):
        """Retorna uma cópia do empréstimo solicitado."""

        return deepcopy(
            self._localizar_emprestimo(emprestimo_id)
        )

    def registrar_devolucao(self, emprestimo_id):
        """RF07: registra a devolução de um livro emprestado."""

        emprestimo = self._localizar_emprestimo(
            emprestimo_id
        )

        if emprestimo["status"] != "ativo":
            raise ValueError(
                "Este empréstimo já foi devolvido."
            )

        livro = self._localizar_livro(
            emprestimo["livro_id"]
        )

        # RN06: disponibilizar novamente o livro.
        emprestimo["status"] = "devolvido"
        livro["disponivel"] = True

        return deepcopy(emprestimo)

    def listar_emprestados(self):
        """RF09: retorna os livros atualmente emprestados."""

        return deepcopy([
            livro
            for livro in self.livros
            if not livro["disponivel"]
        ])

    def listar_emprestimos(self, somente_ativos=False):
        """Retorna o histórico ou somente empréstimos ativos."""

        if somente_ativos:
            return deepcopy([
                emprestimo
                for emprestimo in self.emprestimos
                if emprestimo["status"] == "ativo"
            ])

        return deepcopy(self.emprestimos)

    def consultar_emprestimos_usuario(
        self,
        usuario_id,
        somente_ativos=False
    ):
        """Consulta os empréstimos de um usuário cadastrado."""

        self._localizar_usuario(usuario_id)

        return deepcopy([
            emprestimo
            for emprestimo in self.emprestimos
            if emprestimo["usuario_id"] == usuario_id
            and (
                not somente_ativos
                or emprestimo["status"] == "ativo"
            )
        ])

    def carregar_emprestimos_demo(self):
        """Registra três empréstimos no cenário de demonstração."""

        if self.emprestimos or self._proximo_id_emprestimo != 1:
            raise ValueError(
                "A carga exige um histórico inicial vazio."
            )

        registros = [
            (2, 1),
            (3, 2),
            (8, 3),
        ]

        # Validar todos os registros antes de alterar o acervo.
        for livro_id, usuario_id in registros:
            livro = self._localizar_livro(livro_id)
            self._localizar_usuario(usuario_id)

            if not livro["disponivel"]:
                raise ValueError(
                    "O acervo não está disponível para a carga."
                )

        for livro_id, usuario_id in registros:
            self.registrar_emprestimo(
                livro_id,
                usuario_id
            )

        return self.listar_emprestimos(
            somente_ativos=True
        )


def demonstrar_acervo():
    """Exibe o acervo inicial para validação do desenvolvimento."""

    biblioteca = Biblioteca()
    biblioteca.carregar_acervo_demo()

    print("\n" + "=" * 65)
    print("SISTEMA DE GERENCIAMENTO DE BIBLIOTECA")
    print("SENAC | Projeto Final Integrador")
    print("=" * 65)

    for livro in biblioteca.listar_livros():
        print(f"\nID: {livro['id']:03d}")
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Categoria: {livro['categoria']}")

        status = (
            "Disponível"
            if livro["disponivel"]
            else "Emprestado"
        )

        print(f"Situação: {status}")

    print("\n" + "=" * 65)
    print(f"Total de livros: {len(biblioteca.listar_livros())}")
    print(f"Disponíveis: {len(biblioteca.listar_disponiveis())}")
    print("=" * 65)


if __name__ == "__main__":
    demonstrar_acervo()
