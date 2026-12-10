# Importacao das bibliotecas
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from markupsafe import escape

# Inicializacao da aplicacao Flask
app = Flask(__name__)

# Configuracao do banco de dados
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///usuarios.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Integracao do SQLAlchemy com Flask
db = SQLAlchemy(app)

# Modelo de dados
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

# Criacao do banco de dados
with app.app_context():
    db.create_all()

# Rota inicial
@app.route("/")
def index():
    return "Bem-vindo ao Sistema de Cadastro de Usuarios!"

# Rota para cadastrar usuarios
@app.route("/add_User/<nome>/<email>")
def add_User(nome, email):
    novo_usuario = Usuario(nome=nome, email=email)

    db.session.add(novo_usuario)
    db.session.commit()

    return f"Usuario {escape(nome)} adicionado com sucesso!"

# Rota para listar usuarios
@app.route("/usuarios")
def list_users():
    usuarios = Usuario.query.all()

    return "<br>".join(
        f"ID: {usuario.id} | Nome: {escape(usuario.nome)} | Email: {escape(usuario.email)}"
        for usuario in usuarios
    )

# Inicializacao do servidor
if __name__ == "__main__":
    app.run(debug=True)
