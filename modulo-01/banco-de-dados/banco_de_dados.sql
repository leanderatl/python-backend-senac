-- SENAC - Desenvolvimento Web Back-End
-- Modulo 1 - Banco de Dados
-- Autor: Leandro Martins Carneiro
-- Revisao pratica consolidada
-- SGBD: PostgreSQL

BEGIN;

-- Criacao de um schema exclusivo para o laboratorio
CREATE SCHEMA senac_modulo_01;

SET LOCAL search_path TO senac_modulo_01;

-- DDL: Criacao das tabelas

CREATE TABLE pessoa (
    id_pessoa INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    data_nascimento DATE NOT NULL
);

CREATE TABLE veiculo (
    id_veiculo INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_pessoa INTEGER NOT NULL,
    placa VARCHAR(10) NOT NULL UNIQUE,
    cor VARCHAR(30) NOT NULL,
    marca VARCHAR(50) NOT NULL,

    CONSTRAINT fk_veiculo_pessoa
        FOREIGN KEY (id_pessoa)
        REFERENCES pessoa(id_pessoa)
);

-- DML: Insercao de dados ficticios

INSERT INTO pessoa (nome, data_nascimento)
VALUES
    ('Pessoa A', '1985-05-10'),
    ('Pessoa B', '1990-08-15'),
    ('Pessoa C', '1995-03-20');

INSERT INTO veiculo (id_pessoa, placa, cor, marca)
VALUES
    (1, 'AAA0001', 'Preto', 'Renault'),
    (1, 'AAA0002', 'Branco', 'Toyota'),
    (2, 'AAA0003', 'Prata', 'Honda');

-- DML: Atualizacao de registros

UPDATE veiculo
SET cor = 'Azul'
WHERE id_veiculo = 3;

-- DML: Exclusao de registro temporario

INSERT INTO veiculo (id_pessoa, placa, cor, marca)
VALUES (2, 'TEST000', 'Branco', 'Fiat');

DELETE FROM veiculo
WHERE placa = 'TEST000';

-- DQL: Consulta de pessoas

SELECT *
FROM pessoa
ORDER BY nome;

-- DQL: Consulta com filtro

SELECT *
FROM veiculo
WHERE cor = 'Preto';

-- INNER JOIN: Pessoas que possuem veiculos

SELECT
    p.nome,
    v.placa,
    v.marca,
    v.cor
FROM pessoa p
INNER JOIN veiculo v
    ON p.id_pessoa = v.id_pessoa
ORDER BY p.nome, v.placa;

-- LEFT JOIN: Todas as pessoas, inclusive sem veiculos

SELECT
    p.nome,
    v.marca,
    v.placa
FROM pessoa p
LEFT JOIN veiculo v
    ON p.id_pessoa = v.id_pessoa
ORDER BY p.nome, v.placa;

-- Agregacao: Quantidade de veiculos por pessoa

SELECT
    p.nome,
    COUNT(v.id_veiculo) AS total_veiculos
FROM pessoa p
LEFT JOIN veiculo v
    ON p.id_pessoa = v.id_pessoa
GROUP BY p.id_pessoa, p.nome
ORDER BY total_veiculos DESC, p.nome;

-- Funcao de data: Calculo da idade

SELECT
    nome,
    EXTRACT(YEAR FROM AGE(data_nascimento)) AS idade
FROM pessoa;

COMMIT;
