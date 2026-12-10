# Sistema Web de Cadastro de Usuarios

## 1. Sobre o projeto

Projeto academico desenvolvido durante o Modulo 3 do curso
de Desenvolvimento Web Back-End do SENAC.

A aplicacao demonstra a integracao entre Python, Flask,
SQLAlchemy e SQLite para cadastro e listagem de usuarios.

## 2. Objetivos

- Desenvolver uma aplicacao web com Flask.
- Aplicar conceitos de Programacao Orientada a Objetos.
- Integrar Python com um banco de dados relacional.
- Implementar rotas e endpoints.
- Realizar insercoes e consultas.
- Validar restricoes de integridade do banco de dados.

## 3. Tecnologias utilizadas

| Tecnologia | Versao |
|---|---|
| Python | 3.12.7 |
| Flask | 3.1.3 |
| Flask-SQLAlchemy | 3.1.1 |
| SQLAlchemy | 2.1.10 |
| SQLite | 3.45.3 |
| PowerShell | Ambiente de desenvolvimento |

## 4. Arquitetura

```text
Navegador Web
      |
      v
Flask - Rotas e endpoints
      |
      v
SQLAlchemy - ORM
      |
      v
SQLite - usuarios.db
```

## 5. Modelo de dados

Tabela: usuario

| Campo | Tipo | Restricao |
|---|---|---|
| id | INTEGER | PRIMARY KEY |
| nome | VARCHAR(100) | NOT NULL |
| email | VARCHAR(120) | UNIQUE, NOT NULL |

## 6. Regras de negocio

- Cada usuario possui um identificador exclusivo.
- O nome nao pode ser nulo.
- O email nao pode ser nulo.
- Nomes duplicados sao permitidos.
- Emails duplicados sao proibidos.

## 7. Endpoints

| Metodo | Rota | Finalidade |
|---|---|---|
| GET | / | Pagina inicial |
| GET | /add_User/<nome>/<email> | Cadastro |
| GET | /usuarios | Listagem |

## 8. Instalacao e execucao

No PowerShell, dentro do diretorio do projeto:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Acesse:

http://127.0.0.1:5000

## 9. Exemplos de utilizacao

Cadastrar Rafael:

http://127.0.0.1:5000/add_User/Rafael/Rafael@exemplo.com

Cadastrar Joao:

http://127.0.0.1:5000/add_User/Joao/joao@provedor.com

Listar usuarios:

http://127.0.0.1:5000/usuarios

## 10. Testes funcionais

| ID | Cenario | Resultado |
|---|---|---|
| CT-01 | Cadastro de usuario | Aprovado |
| CT-02 | Nome duplicado | Permitido |
| CT-03 | Email duplicado | Bloqueado |
| CT-04 | Consulta apos erro | Aprovado |
| CT-05 | Chave primaria exclusiva | Preservada |

Testes manuais realizados em ambiente local.

## 11. Estrutura do projeto

```text
flask-sqlalchemy/
    app.py
    requirements.txt
    .gitignore
    README.md
```

O banco de dados e criado automaticamente na pasta instance.

## 12. Limitacoes

- Aplicacao destinada ao aprendizado academico.
- Cadastro realizado via GET para reproduzir a aula.
- Nao possui autenticacao ou controle de acesso.
- Nao possui interface grafica elaborada.
- Nao possui tratamento personalizado de excecoes.
- Nao possui validacao completa de emails.
- SQLite nao impoe os limites declarados de VARCHAR.
- Servidor de desenvolvimento inadequado para producao.

## 13. Melhorias futuras

- Implementar cadastro via POST.
- Desenvolver formularios HTML.
- Implementar tratamento de excecoes.
- Adicionar validacao de dados.
- Implementar testes automatizados.
- Desenvolver operacoes de atualizacao e exclusao.

## 14. Referencia academica

SENAC - Desenvolvimento Web Back-End.
Modulo 3 - Flask e SQL.
Material didatico de 2024.

Implementacao reconstruida com base nos ensinamentos
apresentados na transcricao da aula.

## 15. Autor

Leandro Martins Carneiro

GitHub: https://github.com/leanderatl
