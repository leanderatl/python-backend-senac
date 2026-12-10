# SENAC - Desenvolvimento Web Back-End

## Modulo 1 - Banco de Dados

**Autor:** Leandro Martins Carneiro

**Data da consolidacao:** 10/12/2026

## 1. Objetivo

Registrar os conhecimentos fundamentais adquiridos
no Modulo 1 do curso de Desenvolvimento Web Back-End
do SENAC.

Este material constitui uma revisao pratica consolidada,
baseada nos materiais didaticos do curso, e nao uma
reproducao da atividade avaliativa original.

## 2. Tecnologias

- SQL
- PostgreSQL
- Windows PowerShell
- Git e GitHub

## 3. Modelagem conceitual

Uma pessoa pode possuir varios veiculos.
Cada veiculo pertence a uma unica pessoa.

Relacionamento: 1:N.

    PESSOA (1) ---- POSSUI ---- (N) VEICULO

## 4. Modelo logico

```mermaid
erDiagram
    PESSOA ||--o{ VEICULO : possui

    PESSOA {
        integer id_pessoa PK
        varchar nome
        date data_nascimento
    }

    VEICULO {
        integer id_veiculo PK
        integer id_pessoa FK
        varchar placa UK
        varchar cor
        varchar marca
    }
```

## 5. Conteudos aplicados

- Modelagem entidade-relacionamento.
- Chaves primarias e estrangeiras.
- Integridade referencial.
- Restricoes NOT NULL e UNIQUE.
- DDL: CREATE TABLE.
- DML: INSERT, UPDATE e DELETE.
- DQL: SELECT, WHERE e ORDER BY.
- INNER JOIN e LEFT JOIN.
- GROUP BY e COUNT.
- Funcoes de data.

## 6. Estrutura

    banco-de-dados/
    |-- README.md
    |-- banco_de_dados.sql

## 7. Execucao

Executar o arquivo banco_de_dados.sql em um banco
PostgreSQL destinado a estudos.

O script cria um schema exclusivo chamado
senac_modulo_01.

Executar apenas uma vez por banco de dados, pois
o schema nao deve existir previamente.

Todos os registros utilizados sao ficticios.

## 8. Adaptacoes tecnicas

A sintaxe SQL foi adaptada ao PostgreSQL.

A idade e calculada a partir da data de nascimento,
evitando o armazenamento de um atributo que se
desatualiza com o tempo.

## 9. Escopo

Revisao introdutoria dos fundamentos de banco de dados.

Funcoes personalizadas, procedimentos armazenados
e outros recursos avancados nao fazem parte desta
implementacao simplificada.

Projeto academico baseado nos conteudos do SENAC.

## 10. Validacao pratica

Data: 10/12/2026.

- SGBD: PostgreSQL 18.
- Banco: senac_backend_modulo_01.
- Execucao integral do script SQL: sucesso.
- Pessoas cadastradas: 3.
- Veiculos cadastrados: 3.
- Codificacao: UTF-8 sem BOM.
- Resultado: DRS.
