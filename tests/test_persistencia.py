from datetime import date

from app import create_app, db
from app.models import Atleta
from app.services import (
    cadastrar_atleta,
    atualizar_atleta,
    excluir_atleta,
    obter_indicadores
)


def criar_app_temporaria(tmp_path):
    caminho = tmp_path / "incluisport_teste.db"

    return create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": (
            f"sqlite:///{caminho.as_posix()}"
        ),
        "SECRET_KEY": "incluisport-test"
    })


def dados_atleta(nome="Ana Martins", status="Ativo"):
    return {
        "nome": nome,
        "data_nascimento": "2000-08-15",
        "telefone": "(19) 90000-0000",
        "modalidade": "Natação",
        "status": status
    }


# Teste 1 - Persistência do cadastro
def test_persistencia_cadastro(tmp_path):
    app1 = criar_app_temporaria(tmp_path)

    with app1.app_context():
        atleta = cadastrar_atleta(dados_atleta())
        atleta_id = atleta.id

        db.session.remove()
        db.engine.dispose()

    app2 = criar_app_temporaria(tmp_path)

    with app2.app_context():
        atleta = db.session.get(Atleta, atleta_id)

        assert atleta is not None
        assert atleta.nome == "Ana Martins"
        assert atleta.modalidade == "Natação"
        assert atleta.telefone == "(19) 90000-0000"
        assert atleta.data_nascimento == date(2000, 8, 15)
        assert atleta.status == "Ativo"

        db.session.remove()
        db.engine.dispose()


# Teste 2 - Persistência da edição
def test_persistencia_edicao(tmp_path):
    app1 = criar_app_temporaria(tmp_path)

    with app1.app_context():
        atleta = cadastrar_atleta(dados_atleta())
        atleta_id = atleta.id

        dados = dados_atleta(status="Inativo")
        dados["modalidade"] = "Atletismo"

        atualizar_atleta(atleta_id, dados)

        db.session.remove()
        db.engine.dispose()

    app2 = criar_app_temporaria(tmp_path)

    with app2.app_context():
        atleta = db.session.get(Atleta, atleta_id)

        assert atleta is not None
        assert atleta.modalidade == "Atletismo"
        assert atleta.status == "Inativo"

        db.session.remove()
        db.engine.dispose()


# Teste 3 - Persistência da exclusão
def test_persistencia_exclusao(tmp_path):
    app1 = criar_app_temporaria(tmp_path)

    with app1.app_context():
        atleta = cadastrar_atleta(dados_atleta())
        atleta_id = atleta.id

        excluir_atleta(atleta_id)

        db.session.remove()
        db.engine.dispose()

    app2 = criar_app_temporaria(tmp_path)

    with app2.app_context():
        assert db.session.get(Atleta, atleta_id) is None

        db.session.remove()
        db.engine.dispose()


# Teste 4 - Persistência dos indicadores
def test_persistencia_indicadores(tmp_path):
    app1 = criar_app_temporaria(tmp_path)

    with app1.app_context():
        cadastrar_atleta(
            dados_atleta("Ana Martins", "Ativo")
        )

        cadastrar_atleta(
            dados_atleta("Lucas Almeida", "Ativo")
        )

        cadastrar_atleta(
            dados_atleta("Mariana Silva", "Inativo")
        )

        indicadores_antes = obter_indicadores()

        assert indicadores_antes == {
            "total": 3,
            "ativos": 2,
            "inativos": 1
        }

        db.session.remove()
        db.engine.dispose()

    app2 = criar_app_temporaria(tmp_path)

    with app2.app_context():
        indicadores_depois = obter_indicadores()

        assert indicadores_depois == indicadores_antes

        db.session.remove()
        db.engine.dispose()
