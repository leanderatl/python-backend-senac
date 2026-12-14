# Matriz de Rastreabilidade de Requisitos

## SENAC - Projeto Final Integrador

**Sistema:** Biblioteca Digital

**Versão:** 1.0

## 1. Objetivo

Relacionar os requisitos funcionais aos métodos
implementados e às respectivas evidências de testes.

## 2. Requisitos funcionais

| ID | Requisito | Implementação | Testes associados | Status |
|---|---|---|---|---|
| RF01 | Adicionar livros | `adicionar_livro`, `operacao_adicionar_livro` | `test_cadastro_livro_valido`<br>`test_rich_cadastro_manual`<br>`test_e2e_jornada_biblioteca_vazia`<br>`test_e2e_metadados_automaticos` | DRS |
| RF02 | Remover livros | `remover_livro`, `operacao_remover_livro` | `test_remover_livro_disponivel`<br>`test_rich_remocao_confirmada`<br>`test_e2e_remocao_livro_emprestado`<br>`test_e2e_jornada_biblioteca_vazia` | DRS |
| RF03 | Listar acervo | `listar_livros`, `operacao_listar_acervo` | `test_rich_listar_acervo`<br>`test_rich_listar_acervo_vazio`<br>`test_e2e_recuperacao_entradas_invalidas` | DRS |
| RF04 | Registrar usuários | `registrar_usuario`, `operacao_registrar_usuario` | `test_cadastro_usuario_valido`<br>`test_rich_cadastro_usuario`<br>`test_e2e_jornada_biblioteca_vazia` | DRS |
| RF05 | Listar usuários | `listar_usuarios`, `exibir_usuarios` | `test_rich_listar_usuarios`<br>`test_rich_listar_usuarios_vazio`<br>`test_rich_navegacao_menu` | DRS |
| RF06 | Registrar empréstimos | `registrar_emprestimo`, `operacao_registrar_emprestimo` | `test_registrar_emprestimo_valido`<br>`test_rich_registro_emprestimo`<br>`test_e2e_emprestimo_devolucao` | DRS |
| RF07 | Registrar devoluções | `registrar_devolucao`, `operacao_registrar_devolucao` | `test_devolucao_valida`<br>`test_devolucao_duplicada`<br>`test_rich_registro_devolucao`<br>`test_e2e_emprestimo_devolucao` | DRS |
| RF08 | Consultar livros disponíveis | `listar_disponiveis`, `operacao_listar_disponiveis` | `test_integracao_disponibilidade`<br>`test_rich_consulta_disponiveis`<br>`test_e2e_emprestimo_devolucao` | DRS |
| RF09 | Consultar livros emprestados | `listar_emprestados`, `operacao_listar_emprestados` | `test_integracao_consistencia_registros`<br>`test_rich_consulta_emprestados`<br>`test_e2e_emprestimo_devolucao` | DRS |
| RF10 | Pesquisar livros | `pesquisar_livros`, `operacao_pesquisar_livros` | `test_pesquisa_livros`<br>`test_rich_pesquisa`<br>`test_e2e_pesquisa_normalizada` | DRS |
| RF11 | Encerrar sistema | `executar` | `test_rich_navegacao_menu`<br>`test_rich_encerramento_seguro`<br>`test_e2e_inicializacao_demo`<br>`test_e2e_inicializacao_vazia` | DRS |

## 3. Requisitos não funcionais

| ID | Aspecto | Evidência | Status |
|---|---|---|---|
| RNF01 | Usabilidade | Interface Rich e testes funcionais | Validado no escopo acadêmico |
| RNF02 | Validação de entradas | Testes unitários e de integração | DRS |
| RNF03 | Tratamento de exceções | Testes de erros e recuperação | DRS |
| RNF04 | Integridade dos registros | Testes de consistência | DRS no escopo testado |
| RNF05 | Modularidade e documentação | Classes, métodos e Code Review | Revisão documental final pendente |
| RNF06 | Compatibilidade | Python 3.12 e dependências verificadas | DRS |
| RNF07 | Testes automatizados | Pytest: 114 casos aprovados | DRS |
| RNF08 | Versionamento | Sete commits locais na implementação de referência | Publicação pendente |
| RNF09 | Dados fictícios | Registros demonstrativos | Revisão final de privacidade pendente |
| RNF10 | Desempenho | 30 cenários, 900 medições, máximo de 21,1673 ms | DRS - Operações internas |
| RNF11 | Níveis de teste | Testes unitários, integração e E2E | DRS |
| RNF12 | Cobertura de código | 391 de 397 instruções cobertas: 98,49% | DRS |
| RNF13 | Integração contínua | GitHub Actions | Pendente |
| RNF14 | Revisão de código | Parecer técnico e dívida técnica documentada | DRS - Escopo acadêmico |
| RNF15 | Regressão | Execuções consolidadas | DRS |
| RNF16 | Quality Gate | Cobertura de 98,49% e 114 testes aprovados | DRS local - CI pendente |


## 4. Indicadores

- Requisitos funcionais rastreados: 11/11.
- Testes permanentes aprovados: 114/114.
- Última cobertura mensurada: 98,49%.
- Instruções cobertas: 391 de 397.
- Instruções excluídas: 0.
- Cobertura mínima exigida: 90%.

## 5. Limitações

- A aplicação utiliza armazenamento em memória.
- A rastreabilidade não comprova ausência de defeitos.
- A cobertura de instruções não equivale à cobertura de todos os caminhos condicionais.
- A auditoria AST verifica a existência dos métodos e testes associados.
- A aprovação integral depende dos checkpoints restantes.
