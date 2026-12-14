# Relatório de Quality Gate Local

## SENAC - Projeto Final Integrador

**Sistema:** Biblioteca Digital

**Data:** 2026-12-13T23:39:08

## 1. Critérios e resultados

| Critério | Resultado | Status |
|---|---|---|
| Testes automatizados | 114/114 | DRS |
| Testes End-to-End | 12/12 | DRS |
| Rastreabilidade funcional | 11/11 | DRS |
| Desempenho interno | 30/30 cenários | DRS |
| Maior latência interna | 21,1673 ms | DRS |
| Cobertura mínima de 90% | 98.49% | DRS |
| Code Review preliminar | Parecer favorável | DRS |
| Dependências | Sem conflitos detectados | DRS |
| Integração contínua | GitHub Actions | Pendente |
| Documentação final | Revisão e consolidação | Pendente |

## 2. Cobertura de código

- Instruções executáveis: 397.
- Instruções cobertas: 391.
- Instruções ausentes: 6.
- Instruções excluídas: 0.
- Cobertura anterior: 96.47%.
- Cobertura consolidada: 98.49%.
- Evolução: +2.02 pontos percentuais.
- Cobertura mínima exigida: 90%.
- Configuração de subprocessos habilitada.

## 3. Linhas não cobertas

- `biblioteca.py`: [293, 416, 938, 939, 950, 1114].

## 4. Limitações

- A cobertura mensurada é de instruções, não de todos os caminhos.
- O desempenho foi avaliado nas operações internas.
- O parecer técnico não constitui auditoria independente.
- A integração contínua ainda depende da publicação no GitHub.

## 5. Conclusão

**Quality Gate local: DRS.**

A aprovação integral permanece condicionada à
documentação final, publicação, integração contínua
e auditoria de entrega.
