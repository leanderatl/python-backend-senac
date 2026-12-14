# Biblioteca Digital

### Sistema de Gerenciamento de Biblioteca

Projeto Final Integrador — SENAC | Desenvolvimento Web Back-End

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Rich](https://img.shields.io/badge/Rich-15.0.0-7952B3)
![Pytest](https://img.shields.io/badge/Pytest-9.2.0-0A9EDC)
![Tests](https://img.shields.io/badge/Local%20Tests-114%20passed-brightgreen)
![Coverage](https://img.shields.io/badge/Local%20Coverage-98.49%25-brightgreen)
![UML](https://img.shields.io/badge/Modeling-UML-475569)

## Sobre o projeto

A Biblioteca Digital é uma aplicação interativa desenvolvida
em Python para gerenciamento de livros, usuários, empréstimos
e devoluções.

O projeto integra análise de sistemas, estruturas de dados,
programação orientada a objetos, testes automatizados,
versionamento e controle de qualidade.

## Demonstração visual

### Dashboard e menu principal

![Dashboard](assets/screenshots/01-dashboard.png)

### Gerenciamento do acervo

![Acervo](assets/screenshots/02-acervo.png)

### Assistência de metadados

![Metadados](assets/screenshots/03-metadados.png)

A aplicação recupera autor e categoria a partir de títulos
existentes no acervo local, utilizando normalização textual.

### Gerenciamento de empréstimos

[Consultar captura dos empréstimos](assets/screenshots/04-emprestimos.png)

### Testes automatizados

![Testes](assets/screenshots/05-testes.png)

### Cobertura de código

![Cobertura](assets/screenshots/06-cobertura.png)

## Indicadores de qualidade

| Indicador | Resultado |
|---|---:|
| Requisitos funcionais rastreados | 11/11 |
| Requisitos não funcionais documentados | 16 |
| Regras de negócio | 9 |
| Testes automatizados aprovados | 114/114 |
| Testes End-to-End aprovados | 12/12 |
| Cobertura de instruções | 98,49% |
| Instruções cobertas | 391/397 |
| Instruções não cobertas | 6 |
| Instruções excluídas | 0 |
| Cobertura mínima exigida | 90% |
| Cenários de desempenho aprovados | 30/30 |
| Medições de desempenho | 900 |
| Maior latência interna observada | 21,1673 ms |
| Quality Gate local | Aprovado |
| Integração contínua | Pendente |

Resultados locais da implementação consolidada
no commit `1731824`, reconfirmados durante a documentação.

Os badges representam resultados locais, não métricas
dinâmicas de integração contínua.

## Arquitetura

A aplicação utiliza duas classes principais:

- `Biblioteca`: registros e regras de negócio.
- `InterfaceBiblioteca`: apresentação e interação com o operador.

```mermaid
flowchart TD
    A[Operador] --> B[InterfaceBiblioteca]
    B --> C[Biblioteca]
    C --> D[Livros]
    C --> E[Usuarios]
    C --> F[Emprestimos]
    G[Testes automatizados] -.-> B
    G -.-> C
    H[Benchmark] -.-> C
```

A arquitetura separa logicamente apresentação,
regras de negócio e armazenamento em memória.

## Funcionalidades

| Opção | Operação |
|---|---|
| 01 | Adicionar livro |
| 02 | Remover livro |
| 03 | Listar acervo |
| 04 | Registrar usuário |
| 05 | Listar usuários |
| 06 | Registrar empréstimo |
| 07 | Registrar devolução |
| 08 | Consultar livros disponíveis |
| 09 | Consultar livros emprestados |
| 10 | Pesquisar livros |
| 00 | Encerrar sistema |

### Recursos complementares

- Dashboard com indicadores atualizados durante a sessão.
- Identificadores incrementais.
- Assistência de preenchimento de autor e categoria.
- Pesquisa com normalização de acentos e capitalização.
- Confirmação de operações.
- Tratamento de entradas inválidas.
- Histórico de empréstimos e devoluções.
- Modos demonstrativo e vazio.

## Cenário demonstrativo

| Indicador | Quantidade |
|---|---:|
| Livros | 10 |
| Usuários de demonstração | 5 |
| Empréstimos ativos | 3 |
| Livros disponíveis | 7 |
| Disponibilidade | 70% |

O acervo contempla literatura, matemática, estatística,
programação, engenharia de dados, machine learning,
visão computacional, cibersegurança e forense computacional.

## Estruturas de dados

O armazenamento utiliza listas de dicionários.

```mermaid
erDiagram
    LIVRO ||--o{ EMPRESTIMO : possui
    USUARIO ||--o{ EMPRESTIMO : realiza

    LIVRO {
        int id
        string titulo
        string autor
        string categoria
        boolean disponivel
    }

    USUARIO {
        int id
        string nome
    }

    EMPRESTIMO {
        int id
        int livro_id
        int usuario_id
        string titulo_livro
        string nome_usuario
        string status
    }
```

O diagrama representa relacionamentos lógicos no momento
do registro dos empréstimos, não um banco de dados relacional.

Após a devolução e eventual remoção de um livro,
o histórico preserva seu identificador e título.

## Regras de negócio

- Identificadores exclusivos durante a sessão.
- Somente livros disponíveis podem ser emprestados.
- Somente usuários cadastrados podem realizar empréstimos.
- Livros emprestados não podem ser removidos.
- A devolução torna o livro novamente disponível.
- Campos obrigatórios não podem estar vazios.
- Um livro não pode possuir dois empréstimos ativos.
- O menu permanece ativo até o encerramento da aplicação.

## Tecnologias

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Desenvolvimento |
| Rich | Interface via terminal |
| Pytest | Testes automatizados |
| pytest-cov | Mensuração de cobertura |
| Coverage.py | Instrumentação de cobertura |
| ReportLab | Documentação PDF |
| UML | Modelagem de sistemas |
| Git | Controle de versões |
| GitHub | Hospedagem do projeto |
| PowerShell | Automação local |

## Organização dos arquivos

```text
sistema-gerenciamento-biblioteca/
|-- assets/
|   `-- screenshots/
|-- .coveragerc
|-- .gitattributes
|-- .gitignore
|-- README.md
|-- biblioteca.py
|-- test_biblioteca.py
|-- test_biblioteca_e2e.py
|-- benchmark_biblioteca.py
|-- requirements.txt
|-- requirements-docs.txt
|-- gerar_diagrama_uml.py
|-- analise_de_sistemas.md
|-- analise_de_sistemas.pdf
|-- diagrama_casos_de_uso.pdf
|-- documentacao_tecnica.md
|-- matriz_rastreabilidade.md
|-- relatorio_code_review.md
|-- relatorio_desempenho.md
`-- relatorio_quality_gate.md
```

## Instalação

Pré-requisitos: Python 3.12, Git e PowerShell.

```powershell
git clone https://github.com/leanderatl/python-backend-senac.git

Set-Location python-backend-senac\modulo-04\sistema-gerenciamento-biblioteca

py -3.12 -m venv .venv

& .\.venv\Scripts\python.exe -m pip install -r requirements.txt

& .\.venv\Scripts\python.exe -m pip check
```

## Execução

### Modo demonstrativo

```powershell
& .\.venv\Scripts\python.exe biblioteca.py
```

### Modo vazio

```powershell
& .\.venv\Scripts\python.exe biblioteca.py --vazio
```

### Ajuda

```powershell
& .\.venv\Scripts\python.exe biblioteca.py --help
```

## Testes automatizados

A estratégia contempla testes unitários, integração,
interface e testes funcionais End-to-End.

```powershell
& .\.venv\Scripts\python.exe -m pytest -v
```

### Cobertura de código

```powershell
& .\.venv\Scripts\python.exe -m pytest --cov=biblioteca --cov-config=.coveragerc --cov-report=term-missing --cov-report=html:.venv/relatorios/cobertura_html --cov-fail-under=90
```

Visualização do relatório:

```powershell
Start-Process .\.venv\relatorios\cobertura_html\index.html
```

A configuração contempla subprocessos utilizados
pelos testes End-to-End.

### Evolução da cobertura

| Fase | Testes | Cobertura |
|---|---:|---:|
| Testes unitários | 41 | 43,32% |
| Integração e interface | 102 | 96,47% |
| End-to-End | 114 | 98,49% |

A cobertura representa instruções executadas,
não todos os caminhos condicionais possíveis.

## Benchmark de desempenho

Foram avaliadas dez operações internas com acervos
de 100, 500 e 1.000 livros.

- 30 cenários.
- 30 repetições por cenário.
- 900 medições.
- Métricas de mínimo, média, mediana, P95 e máximo.
- Limite de aprovação: menos de 1.000 ms por operação.

A maior latência interna observada foi de 21,1673 ms.

Os resultados são específicos do ambiente local,
sem avaliação de concorrência ou latência completa da interface.

## Documentação

| Documento | Acesso |
|---|---|
| Análise de sistemas | [PDF](analise_de_sistemas.pdf) |
| Requisitos originais | [Markdown](analise_de_sistemas.md) |
| Diagrama UML | [PDF](diagrama_casos_de_uso.pdf) |
| Documentação técnica | [Markdown](documentacao_tecnica.md) |
| Matriz de rastreabilidade | [Markdown](matriz_rastreabilidade.md) |
| Relatório de desempenho | [Markdown](relatorio_desempenho.md) |
| Code Review | [Markdown](relatorio_code_review.md) |
| Quality Gate | [Markdown](relatorio_quality_gate.md) |

### Dependências documentais

```powershell
& .\.venv\Scripts\python.exe -m pip install -r requirements-docs.txt
```

O gerador do UML está disponível em
[gerar_diagrama_uml.py](gerar_diagrama_uml.py).

O script original de geração do PDF de análise de sistemas
não foi preservado.

## Versionamento

| Commit | Implementação |
|---|---|
| `59aa2b2` | Requisitos, UML e livros |
| `5840cd8` | Gerenciamento de usuários |
| `f5f1a4d` | Empréstimos e devoluções |
| `4c3d0bc` | Interface Rich CLI |
| `c017637` | Testes unitários |
| `7861dc6` | Integração e interface |
| `1731824` | Testes E2E e Quality Gate |

O desenvolvimento utiliza branches, commits incrementais
e o protocolo de validação DRS/NDRS.

- DRS: Deu Resultado Esperado.
- NDRS: Não Deu Resultado Esperado.

## Segurança e limitações

- Aplicação acadêmica de execução local.
- Armazenamento em memória.
- Sem banco de dados persistente.
- Sem autenticação ou controle de acesso.
- Sem integração com APIs externas.
- Sem avaliação de carga concorrente.
- Sem auditoria independente de segurança.
- Não destinada ao tratamento de dados pessoais reais.

Testes aprovados e cobertura elevada não garantem
a ausência de defeitos.

## Evoluções futuras

- Interface web como prova de conceito independente.
- Integração com serviços de metadados bibliográficos.
- Persistência em banco de dados.
- Aprimoramento do encapsulamento.
- Ampliação da análise estática e cobertura condicional.

Essas evoluções não integram a entrega acadêmica atual.

## Autor

**Leandro Martins Carneiro**

Projeto Final Integrador — Desenvolvimento Web Back-End.

SENAC | 2026

[GitHub](https://github.com/leanderatl)

## Validação final do projeto

- Testes automatizados: 114/114 aprovados.
- Cobertura Windows: 98,49%.
- Cobertura Ubuntu: 98,49%.
- Quality Gate: aprovado (mínimo de 90%).
- GitHub Actions: execução bem-sucedida.
- Bandit: nenhum achado de severidade média ou alta.
- pip-audit: nenhuma vulnerabilidade conhecida reportada.
- Code Review: parecer favorável ao escopo acadêmico.
- Pull Request #1: integrado à branch main.

### Evidência da integração contínua

![Cobertura CI Ubuntu](assets/screenshots/07-cobertura-ci-ubuntu.png)

[Pull Request #1](https://github.com/leanderatl/python-backend-senac/pull/1)

### Limitações técnicas

O sistema utiliza armazenamento em memória, sem persistência,
concorrência ou garantias transacionais formais.
Esses recursos estão fora do escopo acadêmico atual.
