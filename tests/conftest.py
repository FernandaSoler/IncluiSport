import pytest
from html.parser import HTMLParser

from app import create_app, db


# Identificação do token CSRF nos formulários HTML
class CSRFTokenParser(HTMLParser):

    def __init__(self):
        super().__init__()
        self.token = None

    def handle_starttag(self, tag, attrs):
        atributos = dict(attrs)

        if (
            tag == "input"
            and atributos.get("name") == "csrf_token"
        ):
            self.token = atributos.get("value")


# Configuração do ambiente de testes
@pytest.fixture
def app():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SECRET_KEY": "incluisport-test",
        "WTF_CSRF_ENABLED": True
    })

    with app.app_context():
        yield app
        db.session.remove()
        db.drop_all()


# Cliente de testes do Flask
@pytest.fixture
def client(app):
    return app.test_client()


# Obtenção de um token CSRF válido
@pytest.fixture
def obter_csrf(client):

    def obter_token(rota="/atletas/cadastrar"):
        resposta = client.get(rota)

        assert resposta.status_code == 200

        parser = CSRFTokenParser()
        parser.feed(resposta.get_data(as_text=True))

        assert parser.token, "Token CSRF não encontrado."

        return parser.token

    return obter_token
