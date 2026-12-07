from app import db
from app.models import Atleta
from app.services import cadastrar_atleta


# Dados fictícios utilizados nos testes de segurança
def dados_atleta():
    return {
        "nome": "Atleta Teste Seguranca",
        "data_nascimento": "2000-08-15",
        "telefone": "(19) 90000-0000",
        "modalidade": "Natação",
        "status": "Ativo"
    }


# ==========================================
# SEGURANÇA NO CADASTRO
# ==========================================

# Teste 1 - Cadastro sem token CSRF
def test_cadastro_sem_csrf(client, obter_csrf):
    obter_csrf()

    resposta = client.post(
        "/atletas/cadastrar",
        data=dados_atleta()
    )

    assert resposta.status_code == 400
    assert Atleta.query.count() == 0


# Teste 2 - Cadastro com token CSRF inválido
def test_cadastro_csrf_invalido(client, obter_csrf):
    obter_csrf()

    dados = dados_atleta()
    dados["csrf_token"] = "token-invalido"

    resposta = client.post(
        "/atletas/cadastrar",
        data=dados
    )

    assert resposta.status_code == 400
    assert Atleta.query.count() == 0


# Teste 3 - Cadastro com token CSRF válido
def test_cadastro_csrf_valido(client, obter_csrf):
    dados = dados_atleta()
    dados["csrf_token"] = obter_csrf()

    resposta = client.post(
        "/atletas/cadastrar",
        data=dados,
        follow_redirects=True
    )

    assert resposta.status_code == 200
    assert Atleta.query.count() == 1

    atleta = Atleta.query.first()

    assert atleta.nome == "Atleta Teste Seguranca"
    assert atleta.modalidade == "Natação"


# ==========================================
# SEGURANÇA NA EDIÇÃO
# ==========================================

# Teste 4 - Edição sem token CSRF
def test_edicao_sem_csrf(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    obter_csrf(f"/atletas/{atleta_id}/editar")

    dados = dados_atleta()
    dados["modalidade"] = "Atletismo"

    resposta = client.post(
        f"/atletas/{atleta_id}/editar",
        data=dados
    )

    assert resposta.status_code == 400

    db.session.expire_all()

    atleta_atualizado = db.session.get(
        Atleta, atleta_id
    )

    assert atleta_atualizado.modalidade == "Natação"


# Teste 5 - Edição com token CSRF inválido
def test_edicao_csrf_invalido(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    obter_csrf(f"/atletas/{atleta_id}/editar")

    dados = dados_atleta()
    dados["modalidade"] = "Atletismo"
    dados["csrf_token"] = "token-invalido"

    resposta = client.post(
        f"/atletas/{atleta_id}/editar",
        data=dados
    )

    assert resposta.status_code == 400

    db.session.expire_all()

    atleta_atualizado = db.session.get(
        Atleta, atleta_id
    )

    assert atleta_atualizado.modalidade == "Natação"


# Teste 6 - Edição com token CSRF válido
def test_edicao_csrf_valido(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    dados = dados_atleta()
    dados["modalidade"] = "Atletismo"

    dados["csrf_token"] = obter_csrf(
        f"/atletas/{atleta_id}/editar"
    )

    resposta = client.post(
        f"/atletas/{atleta_id}/editar",
        data=dados,
        follow_redirects=True
    )

    assert resposta.status_code == 200

    db.session.expire_all()

    atleta_atualizado = db.session.get(
        Atleta, atleta_id
    )

    assert atleta_atualizado.modalidade == "Atletismo"


# ==========================================
# SEGURANÇA NA EXCLUSÃO
# ==========================================

# Teste 7 - Exclusão sem token CSRF
def test_exclusao_sem_csrf(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    obter_csrf("/atletas")

    resposta = client.post(
        f"/atletas/{atleta_id}/excluir"
    )

    assert resposta.status_code == 400

    db.session.expire_all()

    assert db.session.get(Atleta, atleta_id) is not None
    assert Atleta.query.count() == 1


# Teste 8 - Exclusão com token CSRF inválido
def test_exclusao_csrf_invalido(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    obter_csrf("/atletas")

    resposta = client.post(
        f"/atletas/{atleta_id}/excluir",
        data={
            "csrf_token": "token-invalido"
        }
    )

    assert resposta.status_code == 400

    db.session.expire_all()

    assert db.session.get(Atleta, atleta_id) is not None
    assert Atleta.query.count() == 1


# Teste 9 - Exclusão com token CSRF válido
def test_exclusao_csrf_valido(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    resposta = client.post(
        f"/atletas/{atleta_id}/excluir",
        data={
            "csrf_token": obter_csrf("/atletas")
        },
        follow_redirects=True
    )

    assert resposta.status_code == 200

    db.session.expire_all()

    assert db.session.get(Atleta, atleta_id) is None
    assert Atleta.query.count() == 0
