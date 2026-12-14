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


# ============================================================
# CAMADA DE APRESENTAÇÃO - RICH CLI
# ============================================================

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich.text import Text
from rich.progress_bar import ProgressBar
from rich.prompt import Prompt


from rich.theme import Theme

# Paleta de alto contraste para a interface CLI.
TEMA_BIBLIOTECA = Theme({
    "cyan": "#67e8f9",
    "blue": "#93c5fd",
    "green": "#86efac",
    "yellow": "#fde047",
    "red": "#fca5a5",
    "magenta": "#d8b4fe",
    "white": "#e2e8f0",
    "bold cyan": "bold #67e8f9",
    "bold blue": "bold #93c5fd",
    "bold green": "bold #86efac",
    "bold yellow": "bold #fde047",
    "bold red": "bold #fca5a5",
    "bold magenta": "bold #d8b4fe",
    "dim": "#cbd5e1"
})

class InterfaceBiblioteca:
    """Interface de apresentação do sistema de biblioteca."""

    def __init__(self, biblioteca, console=None):
        self.biblioteca = biblioteca
        self.console = (
            console if console is not None
            else Console(theme=TEMA_BIBLIOTECA)
        )

    def exibir_cabecalho(self):
        """Apresenta a identificação do sistema."""

        texto = Text(justify="center")

        texto.append(
            "BIBLIOTECA DIGITAL\n",
            style="bold cyan"
        )

        texto.append(
            "SENAC - Projeto Final Integrador\n",
            style="white"
        )

        texto.append(
            "Sistema de Gerenciamento | v1.0",
            style="dim"
        )

        self.console.print(
            Panel(
                texto,
                border_style="cyan",
                padding=(1, 2)
            )
        )

    def obter_indicadores(self):
        """Consulta os indicadores atuais da biblioteca."""

        total = len(self.biblioteca.listar_livros())
        usuarios = len(self.biblioteca.listar_usuarios())
        disponiveis = len(self.biblioteca.listar_disponiveis())
        emprestados = len(self.biblioteca.listar_emprestados())

        percentual = (
            disponiveis / total * 100
            if total > 0 else 0
        )

        return {
            "total": total,
            "usuarios": usuarios,
            "disponiveis": disponiveis,
            "emprestados": emprestados,
            "percentual": percentual
        }

    def exibir_dashboard(self):
        """Apresenta os indicadores de disponibilidade."""

        indicadores = self.obter_indicadores()

        paineis = []

        dados = [
            ("Acervo", indicadores["total"], "cyan"),
            ("Usuários", indicadores["usuarios"], "magenta"),
            ("Disponíveis", indicadores["disponiveis"], "green"),
            ("Emprestados", indicadores["emprestados"], "yellow")
        ]

        for titulo, valor, cor in dados:

            paineis.append(
                Panel(
                    Text(
                        str(valor),
                        justify="center",
                        style=f"bold {cor}"
                    ),
                    title=titulo,
                    border_style=cor,
                    width=19
                )
            )

        self.console.print(
            Columns(
                paineis,
                equal=True,
                expand=True
            )
        )

        total = indicadores["total"]
        disponiveis = indicadores["disponiveis"]
        emprestados = indicadores["emprestados"]

        percentual = (
            f"{indicadores['percentual']:.1f}"
            .replace(".", ",")
        )

        conteudo = Table.grid(expand=True)

        conteudo.add_column(ratio=1)
        conteudo.add_column(justify="right")

        conteudo.add_row(
            Text(
                "DISPONIBILIDADE DO ACERVO",
                style="bold cyan"
            ),
            Text(
                f"{percentual}%",
                style="bold green"
            )
        )

        if total > 0:

            barra = ProgressBar(
                total=total,
                completed=disponiveis,
                width=None,
                style="yellow",
                complete_style="green",
                finished_style="green"
            )

            conteudo.add_row(barra, "")

        else:

            conteudo.add_row(
                Text(
                    "Nenhum livro cadastrado.",
                    style="dim"
                ),
                ""
            )

        conteudo.add_row(
            Text(
                f"{disponiveis} disponíveis",
                style="green"
            ),
            Text(
                f"{emprestados} emprestados",
                style="yellow"
            )
        )

        self.console.print(
            Panel(
                conteudo,
                border_style="cyan"
            )
        )

    def confirmar_acao(self, mensagem, padrao=False):
        """Solicita confirmação em português."""

        resposta = Prompt.ask(
            mensagem,
            choices=["s", "n"],
            default="s" if padrao else "n",
            case_sensitive=False,
            console=self.console
        )

        return resposta.lower() == "s"

    def exibir_menu(self):
        """Apresenta as opções do sistema."""

        grupos = [
            (
                "GERENCIAMENTO DE LIVROS",
                [
                    ("01", "Adicionar livro"),
                    ("02", "Remover livro"),
                    ("03", "Listar acervo")
                ]
            ),
            (
                "GERENCIAMENTO DE USUÁRIOS",
                [
                    ("04", "Registrar usuário"),
                    ("05", "Listar usuários")
                ]
            ),
            (
                "CONTROLE DE EMPRÉSTIMOS",
                [
                    ("06", "Registrar empréstimo"),
                    ("07", "Registrar devolução"),
                    ("08", "Consultar livros disponíveis"),
                    ("09", "Consultar livros emprestados")
                ]
            ),
            (
                "CONSULTAS E SISTEMA",
                [
                    ("10", "Pesquisar livros"),
                    ("00", "Encerrar sistema")
                ]
            )
        ]

        for titulo, opcoes in grupos:

            tabela = Table.grid(padding=(0, 2))

            tabela.add_column(style="bold cyan")
            tabela.add_column()

            for numero, descricao in opcoes:

                cor = "red" if numero == "00" else "white"

                tabela.add_row(
                    numero,
                    Text(descricao, style=cor)
                )

            self.console.print(
                Panel(
                    tabela,
                    title=titulo,
                    title_align="left",
                    border_style="blue"
                )
            )

    def exibir_tela(self):
        """Renderiza a estrutura principal da aplicação."""

        self.exibir_cabecalho()
        self.exibir_dashboard()
        self.exibir_menu()



    def mensagem(self, texto, sucesso=True):
        """Exibe mensagens sem interpretar dados como markup."""

        cor = "green" if sucesso else "red"

        self.console.print(
            Panel(
                Text(str(texto), style=cor),
                title="Resultado",
                border_style=cor
            )
        )

    def solicitar_texto(self, rotulo):
        """Solicita uma informação textual."""

        return Prompt.ask(
            rotulo,
            console=self.console
        ).strip()

    def solicitar_id(self, rotulo):
        """Solicita um identificador numérico positivo."""

        valor = self.solicitar_texto(rotulo)

        try:
            identificador = int(valor)
        except ValueError:
            raise ValueError(
                "Informe um identificador numérico válido."
            )

        if identificador <= 0:
            raise ValueError(
                "O identificador deve ser maior que zero."
            )

        return identificador

    def exibir_livros(self, livros, titulo="Acervo"):

        if not livros:
            self.console.print(
                "[yellow]Nenhum livro encontrado.[/yellow]"
            )
            return

        tabela = Table(
            title=titulo,
            header_style="bold cyan",
            border_style="blue",
            show_lines=True
        )

        tabela.add_column("ID", justify="right")
        tabela.add_column("Título")
        tabela.add_column("Autor")
        tabela.add_column("Categoria")
        tabela.add_column("Status")

        for livro in livros:

            status = (
                "[green]Disponível[/green]"
                if livro["disponivel"]
                else "[yellow]Emprestado[/yellow]"
            )

            tabela.add_row(
                f"{livro['id']:03d}",
                Text(livro["titulo"]),
                Text(livro["autor"]),
                Text(livro["categoria"]),
                status
            )

        self.console.print(tabela)

    def exibir_usuarios(self):

        usuarios = self.biblioteca.listar_usuarios()

        if not usuarios:
            self.console.print(
                "[yellow]Nenhum usuário cadastrado.[/yellow]"
            )
            return

        tabela = Table(
            title="Usuários cadastrados",
            header_style="bold cyan",
            border_style="blue",
            show_lines=True
        )

        tabela.add_column("ID", justify="right")
        tabela.add_column("Nome")
        tabela.add_column("Empréstimos ativos")

        for usuario in usuarios:

            emprestimos = (
                self.biblioteca.consultar_emprestimos_usuario(
                    usuario["id"],
                    somente_ativos=True
                )
            )

            titulos = ", ".join(
                item["titulo_livro"]
                for item in emprestimos
            )

            tabela.add_row(
                f"{usuario['id']:03d}",
                Text(usuario["nome"]),
                Text(titulos or "Nenhum")
            )

        self.console.print(tabela)

    def exibir_emprestimos(self):

        emprestimos = self.biblioteca.listar_emprestimos(
            somente_ativos=True
        )

        if not emprestimos:
            self.console.print(
                "[yellow]Nenhum empréstimo ativo.[/yellow]"
            )
            return

        tabela = Table(
            title="Empréstimos ativos",
            header_style="bold cyan",
            border_style="blue",
            show_lines=True
        )

        tabela.add_column("ID empréstimo", justify="right")
        tabela.add_column("ID livro", justify="right")
        tabela.add_column("Livro")
        tabela.add_column("Usuário")
        tabela.add_column("Status")

        for emprestimo in emprestimos:

            tabela.add_row(
                f"{emprestimo['id']:03d}",
                f"{emprestimo['livro_id']:03d}",
                Text(emprestimo["titulo_livro"]),
                Text(emprestimo["nome_usuario"]),
                "[yellow]Ativo[/yellow]"
            )

        self.console.print(tabela)

    def consultar_metadados_locais(self, titulo):
        """Recupera metadados de títulos existentes no acervo."""

        titulo = self.biblioteca._validar_texto(
            titulo,
            "Título"
        )

        normalizado = self.biblioteca._normalizar_texto(titulo)

        resultados = []
        metadados_vistos = set()

        for livro in self.biblioteca.listar_livros():

            titulo_existente = (
                self.biblioteca._normalizar_texto(
                    livro["titulo"]
                )
            )

            if titulo_existente != normalizado:
                continue

            chave = (
                self.biblioteca._normalizar_texto(livro["autor"]),
                self.biblioteca._normalizar_texto(livro["categoria"])
            )

            if chave not in metadados_vistos:

                resultados.append(livro)
                metadados_vistos.add(chave)

        return resultados

    def operacao_adicionar_livro(self):
        """Cadastra livros com sugestão de metadados locais."""

        titulo = self.solicitar_texto("Título")

        encontrados = self.consultar_metadados_locais(titulo)

        referencia = None

        if len(encontrados) == 1:

            referencia = encontrados[0]

        elif len(encontrados) > 1:

            self.console.print(
                "[yellow]Foram encontrados registros "
                "com metadados diferentes.[/yellow]"
            )

            self.exibir_livros(
                encontrados,
                "Referências encontradas"
            )

            escolha = self.solicitar_texto(
                "ID da referência ou 0 para cadastro manual"
            )

            if escolha != "0":

                try:
                    referencia_id = int(escolha)
                except ValueError:
                    raise ValueError("ID de referência inválido.")

                referencia = next(
                    (
                        livro for livro in encontrados
                        if livro["id"] == referencia_id
                    ),
                    None
                )

                if referencia is None:
                    raise ValueError(
                        "Referência não encontrada."
                    )

        if referencia is not None:

            self.console.print(
                Panel(
                    Text(
                        f"Título: {referencia['titulo']}\n"
                        f"Autor: {referencia['autor']}\n"
                        f"Categoria: {referencia['categoria']}",
                        style="green"
                    ),
                    title="Metadados encontrados no acervo",
                    border_style="green"
                )
            )

            utilizar = self.confirmar_acao("Utilizar os metadados encontrados?", padrao=True)

            if utilizar:

                titulo = referencia["titulo"]
                autor = referencia["autor"]
                categoria = referencia["categoria"]

            else:

                autor = self.solicitar_texto("Autor")
                categoria = self.solicitar_texto("Categoria")

        else:

            self.console.print(
                "[dim]Cadastro manual de metadados.[/dim]"
            )

            autor = self.solicitar_texto("Autor")
            categoria = self.solicitar_texto("Categoria")

        self.console.print(
            Panel(
                Text(
                    f"Título: {titulo}\n"
                    f"Autor: {autor}\n"
                    f"Categoria: {categoria}"
                ),
                title="Revisão do cadastro",
                border_style="cyan"
            )
        )

        confirmar = self.confirmar_acao("Confirmar cadastro do exemplar?", padrao=True)

        if not confirmar:

            self.console.print(
                "[yellow]Cadastro cancelado.[/yellow]"
            )

            return

        livro = self.biblioteca.adicionar_livro(
            titulo,
            autor,
            categoria
        )

        self.mensagem(
            f"Livro cadastrado: {livro['titulo']} "
            f"(ID {livro['id']:03d})."
        )

    def operacao_remover_livro(self):

        livros = self.biblioteca.listar_livros()

        if not livros:
            self.exibir_livros(livros)
            return

        self.exibir_livros(livros)

        livro_id = self.solicitar_id("ID do livro")

        livro = self.biblioteca.buscar_livro(livro_id)

        if not livro["disponivel"]:
            raise ValueError(
                "Não é permitido remover um livro emprestado."
            )

        confirmar = self.confirmar_acao(Text(f"Confirma a remoção de {livro['titulo']}?"), padrao=False)

        if not confirmar:
            self.console.print("[yellow]Operação cancelada.[/yellow]")
            return

        self.biblioteca.remover_livro(livro_id)

        self.mensagem(
            f"Livro removido: {livro['titulo']}."
        )

    def operacao_listar_acervo(self):

        self.exibir_livros(
            self.biblioteca.listar_livros(),
            "Acervo completo"
        )

    def operacao_registrar_usuario(self):

        nome = self.solicitar_texto("Nome do usuário")

        usuario = self.biblioteca.registrar_usuario(nome)

        self.mensagem(
            f"Usuário cadastrado: {usuario['nome']} "
            f"(ID {usuario['id']:03d})."
        )

    def operacao_registrar_emprestimo(self):

        livros = self.biblioteca.listar_disponiveis()
        usuarios = self.biblioteca.listar_usuarios()

        if not livros:
            raise ValueError("Não há livros disponíveis.")

        if not usuarios:
            raise ValueError("Não há usuários cadastrados.")

        self.exibir_livros(
            livros,
            "Livros disponíveis"
        )

        livro_id = self.solicitar_id("ID do livro")

        self.exibir_usuarios()

        usuario_id = self.solicitar_id("ID do usuário")

        emprestimo = self.biblioteca.registrar_emprestimo(
            livro_id,
            usuario_id
        )

        self.mensagem(
            f"Empréstimo registrado.\n"
            f"ID: {emprestimo['id']:03d}\n"
            f"Livro: {emprestimo['titulo_livro']}\n"
            f"Usuário: {emprestimo['nome_usuario']}"
        )

    def operacao_registrar_devolucao(self):

        ativos = self.biblioteca.listar_emprestimos(
            somente_ativos=True
        )

        if not ativos:
            raise ValueError("Não há empréstimos ativos.")

        self.exibir_emprestimos()

        emprestimo_id = self.solicitar_id(
            "ID do empréstimo"
        )

        emprestimo = self.biblioteca.registrar_devolucao(
            emprestimo_id
        )

        self.mensagem(
            f"Devolução registrada.\n"
            f"Livro: {emprestimo['titulo_livro']}\n"
            f"Usuário: {emprestimo['nome_usuario']}"
        )

    def operacao_listar_disponiveis(self):

        self.exibir_livros(
            self.biblioteca.listar_disponiveis(),
            "Livros disponíveis"
        )

    def operacao_listar_emprestados(self):

        self.exibir_livros(
            self.biblioteca.listar_emprestados(),
            "Livros emprestados"
        )

        self.exibir_emprestimos()

    def operacao_pesquisar_livros(self):

        termo = self.solicitar_texto(
            "Título, autor ou categoria"
        )

        resultados = self.biblioteca.pesquisar_livros(
            termo
        )

        self.exibir_livros(
            resultados,
            "Resultados da pesquisa"
        )

    def executar(self):
        """Mantém o sistema ativo até o encerramento."""

        operacoes = {
            "1": self.operacao_adicionar_livro,
            "2": self.operacao_remover_livro,
            "3": self.operacao_listar_acervo,
            "4": self.operacao_registrar_usuario,
            "5": self.exibir_usuarios,
            "6": self.operacao_registrar_emprestimo,
            "7": self.operacao_registrar_devolucao,
            "8": self.operacao_listar_disponiveis,
            "9": self.operacao_listar_emprestados,
            "10": self.operacao_pesquisar_livros
        }

        while True:

            self.exibir_tela()

            try:

                opcao = self.solicitar_texto(
                    "[bold cyan]Selecione uma opção[/bold cyan]"
                )

                if opcao in ("0", "00"):

                    self.mensagem(
                        "Sistema encerrado com sucesso."
                    )

                    break

                if len(opcao) == 2 and opcao.startswith("0"):
                    opcao = opcao[1:]

                if opcao not in operacoes:
                    raise ValueError("Opção inválida.")

                operacoes[opcao]()

            except ValueError as erro:

                self.mensagem(
                    str(erro),
                    sucesso=False
                )

            except (KeyboardInterrupt, EOFError):

                self.console.print(
                    "\n[yellow]Sessão encerrada.[/yellow]"
                )

                break

            self.console.print()

def criar_biblioteca(demonstracao=True):
    """Inicializa a biblioteca vazia ou demonstrativa."""

    biblioteca = Biblioteca()

    if demonstracao:
        biblioteca.carregar_acervo_demo()
        biblioteca.carregar_usuarios_demo()
        biblioteca.carregar_emprestimos_demo()

    return biblioteca


def main():
    """Ponto de entrada da aplicação."""

    import argparse

    parser = argparse.ArgumentParser(
        description="Sistema de Gerenciamento de Biblioteca"
    )

    parser.add_argument(
        "--vazio",
        action="store_true",
        help="Inicia a biblioteca sem dados demonstrativos."
    )

    argumentos = parser.parse_args()

    biblioteca = criar_biblioteca(
        demonstracao=not argumentos.vazio
    )

    interface = InterfaceBiblioteca(biblioteca)

    interface.executar()


if __name__ == "__main__":
    main()
