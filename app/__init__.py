import os
import secrets

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Inicialização do banco de dados
db = SQLAlchemy()


def create_app(test_config=None):
    app = Flask(__name__)

    # Configuração do banco de dados SQLite
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///incluisport.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Configuração da chave de segurança
    app.config["SECRET_KEY"] = (
        os.getenv("SECRET_KEY") or secrets.token_hex(32)
    )

    # Configuração específica para testes automatizados
    if test_config is not None:
        app.config.update(test_config)

    # Integração do banco de dados com o Flask
    db.init_app(app)

    # Registro das rotas
    from app.routes import main
    app.register_blueprint(main)

    # Criação das tabelas
    with app.app_context():
        from app import models
        db.create_all()

    return app
