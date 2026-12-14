# Documentação Técnica — Biblioteca Digital

## Identificação

- Instituição: SENAC
- Curso: Desenvolvimento Web Back-End
- Projeto: Sistema de Gerenciamento de Biblioteca
- Autor: Leandro Martins Carneiro
- Versão: 1.0
- Referência da implementação validada: commit 1731824

## 1. Objetivo

Complementar a análise de sistemas original com a descrição
da implementação efetivamente desenvolvida e validada.

## 2. Arquitetura

A aplicação utiliza Python orientado a objetos, com duas
classes principais organizadas no arquivo biblioteca.py.

### Biblioteca

Responsável pelas estruturas de dados, validações,
regras de negócio e gerenciamento dos registros.

### InterfaceBiblioteca

Responsável pela apresentação dos dados, dashboard,
menus interativos, confirmações e tratamento de
entradas do operador.

A interface utiliza a biblioteca Rich para apresentação
de tabelas, painéis e indicadores no terminal.

## 3. Modelo de dados

### Livros

| Campo | Tipo |
|---|---|
| id | int |
| titulo | str |
| autor | str |
| categoria | str |
| disponivel | bool |

### Usuários

| Campo | Tipo |
|---|---|
| id | int |
| nome | str |

### Empréstimos

| Campo | Tipo |
|---|---|
| id | int |
| livro_id | int |
| usuario_id | int |
| titulo_livro | str |
| nome_usuario | str |
| status | str |

Os registros são armazenados em listas de dicionários.

Os identificadores são gerados de forma incremental
durante a execução.

Os empréstimos possuem os estados ativo e devolvido.

O título do livro e o nome do usuário são preservados
no histórico do empréstimo como informações descritivas.

## 4. Funcionalidades

| Opção | Funcionalidade |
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

O sistema apresenta indicadores de disponibilidade
atualizados durante a sessão.

## 5. Assistência de metadados

O cadastro de livros consulta os títulos existentes
no acervo local.

Quando encontra uma referência compatível, apresenta
autor e categoria para confirmação do operador.

O operador pode aceitar os metadados sugeridos,
informar novos valores ou cancelar o cadastro.

A pesquisa utiliza normalização de texto para reduzir
diferenças relacionadas a acentos e capitalização.

Não são utilizadas APIs externas nesta versão.

## 6. Modos de execução

### Modo demonstrativo

    python biblioteca.py

Estado inicial:

- 10 livros.
- 5 usuários de demonstração.
- 3 empréstimos ativos.
- 7 livros disponíveis.
- Disponibilidade inicial de 70%.

### Modo vazio

    python biblioteca.py --vazio

Inicia a aplicação sem registros demonstrativos.

### Ajuda

    python biblioteca.py --help

## 7. Controle de qualidade

| Indicador | Resultado |
|---|---|
| Testes automatizados | 114/114 |
| Testes E2E | 12/12 |
| Cobertura de instruções | 98,49% |
| Instruções cobertas | 391/397 |
| Instruções não cobertas | 6 |
| Instruções excluídas | 0 |
| Cobertura mínima | 90% |
| Requisitos funcionais rastreados | 11/11 |
| Cenários de desempenho | 30/30 |
| Medições de desempenho | 900 |
| Maior latência interna | 21,1673 ms |
| Code Review preliminar | Favorável |
| Quality Gate local | DRS |
| Integração contínua | Pendente |

A cobertura inclui os subprocessos executados
pelos testes End-to-End.

Os resultados de desempenho correspondem às operações
internas avaliadas no ambiente local, sem representar
latência completa da interface ou carga concorrente.

## 8. Tecnologias e dependências

- Python 3.12.
- Rich 15.0.0.
- Pytest 9.2.0.
- pytest-cov 7.1.0.
- Coverage.py 7.18.0 na execução validada.
- ReportLab 5.1.3 para geração documental.
- Git e GitHub.
- PowerShell.

As dependências principais estão em requirements.txt.

A dependência documental está em requirements-docs.txt.

O gerador do diagrama UML está versionado.
O gerador original do PDF de análise de sistemas
não foi preservado.

## 9. Segurança e limitações

- Aplicação local, sem autenticação.
- Ausência de persistência em banco de dados.
- Registros mantidos somente durante a sessão.
- Ausência de integração com serviços externos.
- Estruturas de dados internas não totalmente encapsuladas.
- Não destinada ao armazenamento de dados pessoais reais.
- Sem avaliação de carga concorrente.
- Sem auditoria independente de segurança.

A auditoria estática preliminar não identificou operações
sensíveis ou credenciais literais pelas regras utilizadas.

Isso não constitui garantia de ausência de vulnerabilidades.

## 10. Dívida técnica

- Reduzir a complexidade do cadastro de livros.
- Simplificar a seleção de operações do benchmark.
- Ampliar a documentação das funções públicas.
- Aprimorar o encapsulamento das estruturas de dados.
- Avaliar ferramentas especializadas de análise estática.

As oportunidades identificadas não impediram a aprovação
do Quality Gate local no escopo acadêmico.

## 11. Versionamento

A implementação de referência foi desenvolvida
incrementalmente em sete commits.

A publicação e a integração contínua serão
consolidadas nas etapas finais do projeto.

## 12. Documentos relacionados

- analise_de_sistemas.md
- analise_de_sistemas.pdf
- diagrama_casos_de_uso.pdf
- matriz_rastreabilidade.md
- relatorio_desempenho.md
- relatorio_code_review.md
- relatorio_quality_gate.md
