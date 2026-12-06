import os
import secrets

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

# Inicialização das extensões
db = SQLAlchemy()
csrf = CSRFProtect()


def create_app(test_config=None):
    app = Flask(__name__)

    # Configuração do banco de dados SQLite
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///incluisport.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Configuração da chave de segurança
    app.config["SECRET_KEY"] = (
        os.getenv("SECRET_KEY") or secrets.token_hex(32)
    )

    # Configuração da proteção CSRF
    app.config["WTF_CSRF_ENABLED"] = True
    app.config["WTF_CSRF_TIME_LIMIT"] = 3600

    # Configuração específica para testes automatizados
    if test_config is not None:
        app.config.update(test_config)

    # Integração das extensões com o Flask
    db.init_app(app)
    csrf.init_app(app)

    # Registro das rotas
    from app.routes import main
    app.register_blueprint(main)

    # Criação das tabelas
    with app.app_context():
        from app import models
        db.create_all()

    return app
