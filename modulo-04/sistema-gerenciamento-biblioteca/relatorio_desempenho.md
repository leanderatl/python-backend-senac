# Relatório de Desempenho

## SENAC - Projeto Final Integrador

**Sistema:** Biblioteca Digital

**Requisito:** RNF10

**Data:** 2026-12-13T23:35:29

## 1. Ambiente

- Sistema operacional: Windows 10
- Arquitetura: AMD64
- Python: 3.12.7
- Armazenamento: memória RAM.
- Dados: sintéticos.

## 2. Metodologia

- Volumes: 100, 500 e 1.000 livros.
- Dez operações avaliadas por volume.
- Trinta repetições por operação e volume.
- Uma execução de aquecimento por cenário.
- Cronometragem com `time.perf_counter_ns()`.
- Preparação dos dados fora do intervalo medido.
- P95 calculado pelo método nearest rank.
- Limite: tempo máximo observado inferior a 1.000 ms.

## 3. Resultados

Todos os tempos estão expressos em milissegundos.

| ID | Operação | Livros | Mínimo | Média | Mediana | P95 | Máximo | Status |
|---|---|---:|---:|---:|---:|---:|---:|---|
| TP01 | Adicionar livro | 100 | 0.0055 | 0.0060 | 0.0057 | 0.0071 | 0.0083 | DRS |
| TP02 | Buscar livro por ID | 100 | 0.0086 | 0.0095 | 0.0089 | 0.0113 | 0.0155 | DRS |
| TP03 | Pesquisar livros | 100 | 0.9777 | 1.2197 | 1.0514 | 2.6513 | 2.8359 | DRS |
| TP04 | Listar acervo | 100 | 0.3895 | 0.4269 | 0.4020 | 0.6156 | 0.8750 | DRS |
| TP05 | Listar disponíveis | 100 | 0.3699 | 0.4386 | 0.3919 | 0.4497 | 1.7861 | DRS |
| TP06 | Registrar usuário | 100 | 0.0031 | 0.0035 | 0.0034 | 0.0046 | 0.0047 | DRS |
| TP07 | Registrar empréstimo | 100 | 0.0107 | 0.0126 | 0.0111 | 0.0215 | 0.0222 | DRS |
| TP08 | Registrar devolução | 100 | 0.0091 | 0.0101 | 0.0099 | 0.0119 | 0.0126 | DRS |
| TP09 | Remover livro | 100 | 0.0121 | 0.0126 | 0.0124 | 0.0144 | 0.0166 | DRS |
| TP10 | Listar emprestados | 100 | 0.0091 | 0.0102 | 0.0097 | 0.0128 | 0.0148 | DRS |
| TP01 | Adicionar livro | 500 | 0.0064 | 0.0073 | 0.0070 | 0.0087 | 0.0088 | DRS |
| TP02 | Buscar livro por ID | 500 | 0.0247 | 0.0287 | 0.0270 | 0.0363 | 0.0420 | DRS |
| TP03 | Pesquisar livros | 500 | 5.0182 | 7.0258 | 5.3843 | 13.9768 | 21.1673 | DRS |
| TP04 | Listar acervo | 500 | 1.9517 | 2.2750 | 2.0200 | 4.3147 | 4.7162 | DRS |
| TP05 | Listar disponíveis | 500 | 1.9846 | 2.4640 | 2.0705 | 4.8813 | 6.1787 | DRS |
| TP06 | Registrar usuário | 500 | 0.0040 | 0.0054 | 0.0043 | 0.0136 | 0.0223 | DRS |
| TP07 | Registrar empréstimo | 500 | 0.0279 | 0.0365 | 0.0322 | 0.0534 | 0.0672 | DRS |
| TP08 | Registrar devolução | 500 | 0.0254 | 0.0298 | 0.0287 | 0.0319 | 0.0638 | DRS |
| TP09 | Remover livro | 500 | 0.0433 | 0.0973 | 0.0468 | 0.1103 | 1.4103 | DRS |
| TP10 | Listar emprestados | 500 | 0.0232 | 0.0453 | 0.0261 | 0.0302 | 0.5986 | DRS |
| TP01 | Adicionar livro | 1000 | 0.0064 | 0.0080 | 0.0080 | 0.0097 | 0.0113 | DRS |
| TP02 | Buscar livro por ID | 1000 | 0.0467 | 0.0571 | 0.0518 | 0.0810 | 0.1463 | DRS |
| TP03 | Pesquisar livros | 1000 | 10.3143 | 13.1150 | 12.8662 | 16.6463 | 18.1876 | DRS |
| TP04 | Listar acervo | 1000 | 3.8878 | 4.7698 | 4.0870 | 7.0421 | 7.5599 | DRS |
| TP05 | Listar disponíveis | 1000 | 4.0430 | 4.7833 | 4.1949 | 7.0993 | 7.4481 | DRS |
| TP06 | Registrar usuário | 1000 | 0.0044 | 0.0054 | 0.0054 | 0.0066 | 0.0068 | DRS |
| TP07 | Registrar empréstimo | 1000 | 0.0500 | 0.0726 | 0.0604 | 0.0952 | 0.3539 | DRS |
| TP08 | Registrar devolução | 1000 | 0.0467 | 0.0519 | 0.0513 | 0.0589 | 0.0718 | DRS |
| TP09 | Remover livro | 1000 | 0.0867 | 0.1047 | 0.1023 | 0.1338 | 0.1352 | DRS |
| TP10 | Listar emprestados | 1000 | 0.0409 | 0.0476 | 0.0457 | 0.0565 | 0.0862 | DRS |

## 4. Resultado consolidado

- Cenários aprovados: 30/30.
- Total de medições: 900.
- Maior tempo observado: 21.1673 ms.
- Operação correspondente: Pesquisar livros.
- Volume correspondente: 500 livros.
- RNF10 (operações internas): DRS.

## 5. Limitações

- Resultados específicos do ambiente avaliado.
- Não representa teste de carga concorrente.
- Não avalia persistência em banco de dados.
- Não inclui renderização da interface ou espera por entrada humana.
- Não garante o mesmo desempenho em outros equipamentos.
