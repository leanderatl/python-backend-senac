# Desenvolvimento Web Back-End — SENAC

![GitHub Actions](https://github.com/leanderatl/python-backend-senac/actions/workflows/biblioteca-ci.yml/badge.svg?branch=main)

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-336791?logo=postgresql)
![Flask](https://img.shields.io/badge/Flask-Back--End-black?logo=flask)
![Rich](https://img.shields.io/badge/Rich-CLI-7952B3)
![Pytest](https://img.shields.io/badge/Pytest-Testing-green?logo=pytest)
![Git](https://img.shields.io/badge/Git-Versionamento-F05032?logo=git&logoColor=white)

## Sobre o repositório

Repositório acadêmico destinado ao armazenamento de
exercícios, laboratórios e projetos desenvolvidos durante
o curso de Desenvolvimento Web Back-End do SENAC.

O repositório apresenta a evolução dos conhecimentos
adquiridos ao longo dos quatro módulos do curso, desde
os fundamentos de banco de dados até o desenvolvimento
de aplicações web e o controle de qualidade de software.

## Projetos desenvolvidos

### Módulo 1 — Banco de Dados

**Sistema de Pessoas e Veículos**

Revisão prática consolidada dos fundamentos de banco
de dados relacionais, utilizando PostgreSQL 18.

Conteúdos aplicados:

- Modelagem conceitual e lógica.
- Modelo Entidade-Relacionamento (MER).
- Diagrama Entidade-Relacionamento (DER).
- Chaves primárias e estrangeiras.
- Relacionamento 1:N.
- Integridade referencial.
- Comandos DDL, DML e DQL.
- INNER JOIN e LEFT JOIN.
- Agrupamentos e funções SQL.

Validação:

- Execução integral do script SQL.
- 3 pessoas cadastradas.
- 3 veículos cadastrados.
- Resultado: DRS.

[Consultar projeto](modulo-01/banco-de-dados/)

---

### Módulo 2 — Estrutura de Dados

**Sistema de Controle de Compras**

Aplicação Python para manipulação de listas e pilhas,
simulando operações de carrinho de compras.

Funcionalidades:

- Adição de produtos.
- Desfazer operações.
- Refazer operações.
- Finalização de compras.

[Consultar projeto](modulo-02/sistema-controle-compras/)

---

### Módulo 3 — Desenvolvimento Back-End com Python

**Sistema Web de Cadastro de Usuários**

Aplicação web desenvolvida com Flask, SQLAlchemy
e SQLite.

Funcionalidades:

- Inicialização de servidor web local.
- Cadastro de usuários.
- Listagem de usuários.
- Persistência de dados.
- Validação de integridade do banco de dados.
- Restrição de e-mails duplicados.

[Consultar projeto](modulo-03/flask-sqlalchemy/)

---

### Módulo 4 — Testes, Versionamento e Controle de Qualidade

**Laboratório 01 — Tipos de Testes**

Módulo matemático desenvolvido em Python com testes
unitários automatizados utilizando Pytest.

Conteúdos aplicados:

- Testes unitários.
- Asserções.
- Simulação e correção de falhas.
- Tratamento de exceções.
- Testes de regressão.
- Controle de qualidade de software.

Resultados do laboratório:

| Indicador | Resultado |
|---|---:|
| Python | 3.12.7 |
| Pytest | 9.2.0 |
| Funções matemáticas | 3 |
| Funções de teste | 4 |
| Verificações funcionais | 14 |

[Consultar laboratório](modulo-04/tipos-de-testes/)

---

## Projeto Final Integrador — Biblioteca Digital

![Tests](https://img.shields.io/badge/Local%20Tests-114%20passed-brightgreen)
![Coverage](https://img.shields.io/badge/Local%20Coverage-98.49%25-brightgreen)
![Quality Gate](https://img.shields.io/badge/Local%20Quality%20Gate-Passed-brightgreen)

Sistema de gerenciamento de biblioteca desenvolvido
em Python, com interface interativa Rich CLI.

O projeto consolida conhecimentos de análise de sistemas,
estruturas de dados, programação orientada a objetos,
modelagem UML, testes automatizados, documentação
técnica e versionamento.

![Biblioteca Digital](modulo-04/sistema-gerenciamento-biblioteca/assets/screenshots/01-dashboard.png)

### Funcionalidades

- Gerenciamento de livros e usuários.
- Registro de empréstimos e devoluções.
- Consulta de disponibilidade do acervo.
- Pesquisa por título, autor e categoria.
- Assistência de preenchimento de metadados locais.
- Dashboard com indicadores operacionais.
- Histórico de empréstimos.
- Validação de entradas e tratamento de exceções.

### Indicadores de qualidade

| Indicador | Resultado |
|---|---:|
| Requisitos funcionais rastreados | 11/11 |
| Requisitos não funcionais documentados | 16 |
| Regras de negócio | 9 |
| Testes automatizados | 114/114 |
| Testes End-to-End | 12/12 |
| Cobertura de código | 98,49% |
| Linhas de código cobertas | 391/397 |
| Cenários de desempenho aprovados | 30/30 |
| Medições de desempenho | 900 |
| Maior latência interna observada | 21,1673 ms |
| Quality Gate local | Aprovado |
| Integração contínua | Implementada e validada |
| Quality Gate CI | Aprovado |
| Ambientes validados | Windows e Ubuntu |
| Bandit - achados médios e altos | 0 |
| pip-audit - vulnerabilidades conhecidas | 0 reportadas |
| Code Review | Parecer favorável |
| Pull Request #1 | Integrado à main |
| Entrega acadêmica | 14/12/2026 |

Os resultados foram validados localmente no Windows e reconfirmados no Ubuntu por meio do GitHub Actions.

### Evolução da cobertura

| Fase | Testes | Cobertura |
|---|---:|---:|
| Testes unitários | 41 | 43,32% |
| Integração e interface | 102 | 96,47% |
| End-to-End | 114 | 98,49% |

### Documentação do projeto

- [Projeto completo](modulo-04/sistema-gerenciamento-biblioteca/)
- [README técnico](modulo-04/sistema-gerenciamento-biblioteca/README.md)
- [Análise de sistemas](modulo-04/sistema-gerenciamento-biblioteca/analise_de_sistemas.pdf)
- [Diagrama UML](modulo-04/sistema-gerenciamento-biblioteca/diagrama_casos_de_uso.pdf)
- [Matriz de rastreabilidade](modulo-04/sistema-gerenciamento-biblioteca/matriz_rastreabilidade.md)
- [Documentação técnica](modulo-04/sistema-gerenciamento-biblioteca/documentacao_tecnica.md)
- [Relatório de desempenho](modulo-04/sistema-gerenciamento-biblioteca/relatorio_desempenho.md)
- [Code Review](modulo-04/sistema-gerenciamento-biblioteca/relatorio_code_review.md)
- [Quality Gate](modulo-04/sistema-gerenciamento-biblioteca/relatorio_quality_gate.md)

A versão acadêmica utiliza armazenamento em memória,
sem autenticação, banco de dados persistente ou APIs externas.

---

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem de programação |
| SQL | Manipulação e consulta de dados |
| PostgreSQL | Banco de dados relacional |
| SQLite | Banco de dados relacional |
| Mermaid | Modelagem e diagramas |
| UML | Modelagem de sistemas |
| Flask | Desenvolvimento Back-End |
| SQLAlchemy | Mapeamento objeto-relacional |
| Rich | Interface interativa via terminal |
| Pytest | Testes automatizados |
| pytest-cov | Mensuração de cobertura |
| Coverage.py | Instrumentação de cobertura |
| ReportLab | Documentação PDF |
| PowerShell | Ambiente de desenvolvimento |
| Git | Controle de versionamento |
| GitHub | Hospedagem de código-fonte |

## Competências desenvolvidas

- Modelagem de banco de dados.
- Linguagem SQL.
- Integridade referencial.
- Lógica de programação.
- Estruturas de dados.
- Listas, pilhas e dicionários.
- Programação Orientada a Objetos.
- Desenvolvimento Back-End.
- Rotas e endpoints HTTP.
- ORM e persistência de dados.
- Análise de requisitos.
- Modelagem UML.
- Desenvolvimento de interfaces CLI.
- Testes funcionais.
- Testes unitários automatizados.
- Testes de integração.
- Testes End-to-End.
- Testes de regressão.
- Tratamento de exceções.
- Cobertura de código.
- Benchmark de desempenho.
- Rastreabilidade de requisitos.
- Code Review.
- Quality Gate.
- Controle de qualidade de software.
- Documentação técnica.
- Controle de versionamento.

## Estrutura do repositório

```text
python-backend-senac/
|-- README.md
|-- .github/
|   `-- workflows/
|       `-- biblioteca-ci.yml
|-- modulo-01/
|   `-- banco-de-dados/
|       |-- README.md
|       `-- banco_de_dados.sql
|-- modulo-02/
|   `-- sistema-controle-compras/
|       |-- README.md
|       `-- modulo_2_exercicio.py
|-- modulo-03/
|   `-- flask-sqlalchemy/
|       |-- .gitignore
|       |-- README.md
|       |-- app.py
|       `-- requirements.txt
`-- modulo-04/
    |-- tipos-de-testes/
    |   |-- .gitignore
    |   |-- README.md
    |   |-- meu_modulo.py
    |   |-- requirements.txt
    |   `-- test/
    |       `-- test_meu_modulo.py
    `-- sistema-gerenciamento-biblioteca/
        |-- README.md
        |-- biblioteca.py
        |-- test_biblioteca.py
        |-- test_biblioteca_e2e.py
        |-- benchmark_biblioteca.py
        |-- requirements.txt
        |-- requirements-docs.txt
        |-- .coveragerc
        |-- .gitattributes
        |-- .gitignore
        |-- gerar_diagrama_uml.py
        |-- analise_de_sistemas.md
        |-- analise_de_sistemas.pdf
        |-- diagrama_casos_de_uso.pdf
        |-- documentacao_tecnica.md
        |-- matriz_rastreabilidade.md
        |-- relatorio_code_review.md
        |-- relatorio_desempenho.md
        |-- relatorio_quality_gate.md
        |-- meu_projeto_github.txt
        `-- assets/
            `-- screenshots/
```

## Metodologia de desenvolvimento

O desenvolvimento dos projetos segue uma metodologia
incremental, com validação individual das etapas.

### Protocolo DRS/NDRS

| Protocolo | Significado |
|---|---|
| DRS | Deu Resultado Esperado |
| NDRS | Não Deu Resultado Esperado |

Práticas adotadas:

- Desenvolvimento incremental.
- Validação por checkpoints.
- Testes em ambiente local.
- Identificação e correção de falhas.
- Documentação técnica dos projetos.
- Versionamento com Git e GitHub.

No projeto integrador, a metodologia foi ampliada
com rastreabilidade de requisitos, testes de regressão,
mensuração de cobertura, revisão de código e Quality Gate.

## Finalidade

Repositório de natureza acadêmica e educacional.

Os projetos demonstram a aplicação prática dos
conhecimentos adquiridos durante o curso de
Desenvolvimento Web Back-End do SENAC.

O repositório também integra o portfólio técnico
do autor, documentando sua evolução nas áreas de
desenvolvimento de software, banco de dados e
controle de qualidade.

## Autor

**Leandro Martins Carneiro**

GitHub: [leanderatl](https://github.com/leanderatl)

SENAC | 2026
