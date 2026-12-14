# DOCUMENTO DE ANALISE DE SISTEMAS

## Identificacao

- Instituicao: SENAC
- Curso: Desenvolvimento Web Back-End
- Projeto: Sistema de Gerenciamento de Biblioteca
- Autor: Leandro Martins Carneiro
- Versao: 1.0

## 1. Objetivo

Desenvolver um sistema interativo em Python para gerenciamento
de livros, usuarios, emprestimos e devolucoes.

## 2. Requisitos funcionais

| ID | Requisito |
|---|---|
| RF01 | Adicionar livros |
| RF02 | Remover livros |
| RF03 | Listar acervo |
| RF04 | Registrar usuarios |
| RF05 | Listar usuarios |
| RF06 | Registrar emprestimos |
| RF07 | Registrar devolucoes |
| RF08 | Consultar livros disponiveis |
| RF09 | Consultar livros emprestados |
| RF10 | Pesquisar livros por titulo, autor ou categoria |
| RF11 | Encerrar o sistema |

## 3. Requisitos nao funcionais

- RNF01: Interface interativa e intuitiva via terminal.
- RNF02: Validacao das entradas do usuario.
- RNF03: Tratamento de erros e excecoes.
- RNF04: Integridade e consistencia dos registros.
- RNF05: Codigo modular, legivel e documentado.
- RNF06: Compatibilidade com Python 3.12.
- RNF07: Testes automatizados com Pytest.
- RNF08: Versionamento com Git e GitHub.
- RNF09: Utilizacao exclusiva de dados ficticios de usuarios.
- RNF10: Meta de resposta inferior a um segundo para
  operacoes locais com ate 1000 livros, a ser validada.

## 4. Regras de negocio

- RN01: Cada livro possui um identificador exclusivo.
- RN02: Cada usuario possui um identificador exclusivo.
- RN03: Somente livros disponiveis podem ser emprestados.
- RN04: Livros emprestados nao podem ser removidos.
- RN05: Somente usuarios cadastrados podem realizar emprestimos.
- RN06: A devolucao torna o livro novamente disponivel.
- RN07: Campos obrigatorios nao podem estar vazios.
- RN08: Um livro nao pode possuir dois emprestimos ativos.
- RN09: O sistema deve permanecer ativo ate a opcao de sair.

## 5. Estruturas de dados

- Lista de dicionarios para livros.
- Lista de dicionarios para usuarios.
- Lista de dicionarios para emprestimos.
- Identificadores exclusivos para relacionamento dos registros.

## 6. Cenario de demonstracao

- 10 livros cadastrados.
- 5 usuarios ficticios.
- 3 emprestimos ativos.
- 7 livros disponiveis.

## 7. Tecnologias

- Python 3.12.7
- Pytest
- PowerShell
- Git
- GitHub
- UML

## 8. Limitacoes

- Aplicacao academica executada via terminal.
- Dados armazenados em memoria durante a execucao.
- Sem banco de dados persistente.
- Sem interface web ou autenticacao.

## 9. Controle de qualidade

- Testes unitarios.
- Testes de integracao.
- Validacao de entradas invalidas.
- Testes de regras de negocio.
- Desenvolvimento incremental.
- Protocolo DRS/NDRS.

## 10. Repositorio

https://github.com/leanderatl/python-backend-senac


## 11. Engenharia e controle de qualidade

### 11.1 Requisitos complementares

| ID | Requisito |
|---|---|
| RNF11 | Executar testes unitarios, de integracao e de sistema. |
| RNF12 | Medir cobertura de codigo com pytest-cov. |
| RNF13 | Automatizar testes com GitHub Actions. |
| RNF14 | Realizar revisao tecnica do codigo. |
| RNF15 | Executar testes de regressao a cada evolucao. |
| RNF16 | Aplicar criterios de aprovacao antes da entrega. |

### 11.2 Ferramentas de qualidade

- Pytest: testes automatizados.
- pytest-cov: cobertura de codigo.
- GitHub Actions: integracao continua.
- Git: controle de versoes.
- Code Review: revisao tecnica.
- Quality Gate: criterios de aprovacao.

### 11.3 Metas de qualidade

| Indicador | Meta |
|---|---|
| Testes aprovados | 100% |
| Cobertura de codigo | Minimo de 90% |
| Defeitos criticos conhecidos | Zero |
| Integracao continua | Execucao bem-sucedida |
| Requisitos funcionais | Todos validados |
| Regras de negocio | Todas validadas |

### 11.4 Quality Gate

A versao final somente sera considerada aprovada quando:

1. Todos os testes automatizados forem aprovados.
2. A cobertura de codigo atingir pelo menos 90%.
3. Nao existirem defeitos criticos conhecidos.
4. O fluxo de integracao continua for aprovado.
5. Os requisitos funcionais forem validados.
6. A documentacao estiver consistente com o codigo.
7. A revisao tecnica estiver concluida.

### 11.5 Estrategia de versionamento

- Branch main: versao consolidada.
- Branches feature: desenvolvimento de funcionalidades.
- Commits incrementais e descritivos.
- Merge apos validacao tecnica.
- Preservacao do historico de desenvolvimento.

### 11.6 Restricoes de escopo

Jenkins, Selenium e SonarQube nao serao utilizados
nesta versao, considerando a natureza academica
e a interface via terminal.

As metas de qualidade representam criterios planejados,
nao resultados de testes ja executados.
