from datetime import date

from app import db
from app.models import Atleta
from app.services import cadastrar_atleta, listar_atletas


# Dados fictícios utilizados nos testes
def dados_atleta(nome="Ana Martins", status="Ativo"):
    return {
        "nome": nome,
        "data_nascimento": "2000-08-15",
        "telefone": "(19) 90000-0000",
        "modalidade": "Natação",
        "status": status
    }


# Teste 1 - Cadastro de atleta
def test_cadastrar_atleta(client, obter_csrf):
    dados = dados_atleta()
    dados["csrf_token"] = obter_csrf()

    resposta = client.post(
        "/atletas/cadastrar",
        data=dados,
        follow_redirects=True
    )

    assert resposta.status_code == 200

    atleta = Atleta.query.filter_by(
        nome="Ana Martins"
    ).first()

    assert atleta is not None
    assert atleta.nome == "Ana Martins"
    assert atleta.modalidade == "Natação"
    assert atleta.telefone == "(19) 90000-0000"
    assert atleta.data_nascimento == date(2000, 8, 15)
    assert atleta.status == "Ativo"


# Teste 2 - Listagem de atletas
def test_listar_atletas(client):
    cadastrar_atleta(dados_atleta())

    resposta = client.get("/atletas")

    assert resposta.status_code == 200
    assert "Ana Martins" in resposta.get_data(as_text=True)


# Teste 3 - Pesquisa por nome
def test_pesquisar_atleta(client):
    cadastrar_atleta(dados_atleta("Ana Martins"))
    cadastrar_atleta(dados_atleta("Lucas Almeida"))

    resposta = client.get("/atletas?busca=Ana")
    conteudo = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Ana Martins" in conteudo
    assert "Lucas Almeida" not in conteudo


# Teste 4 - Pesquisa sem resultados
def test_pesquisa_sem_resultados(client):
    cadastrar_atleta(dados_atleta())

    resposta = client.get(
        "/atletas?busca=NomeInexistente"
    )

    assert resposta.status_code == 200
    assert "Ana Martins" not in resposta.get_data(as_text=True)


# Teste 5 - Edição de atleta
def test_editar_atleta(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    dados = dados_atleta()
    dados["modalidade"] = "Atletismo"
    dados["telefone"] = "(19) 91111-1111"
    dados["csrf_token"] = obter_csrf(
        f"/atletas/{atleta_id}/editar"
    )

    resposta = client.post(
        f"/atletas/{atleta_id}/editar",
        data=dados,
        follow_redirects=True
    )

    assert resposta.status_code == 200

    atleta_atualizado = db.session.get(
        Atleta, atleta_id
    )

    assert atleta_atualizado.modalidade == "Atletismo"
    assert atleta_atualizado.telefone == "(19) 91111-1111"


# Teste 6 - Exclusão de atleta
def test_excluir_atleta(client, obter_csrf):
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
    assert db.session.get(Atleta, atleta_id) is None


# Teste 7 - Alteração de status
def test_alterar_status_atleta(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    dados = dados_atleta(status="Inativo")
    dados["csrf_token"] = obter_csrf(
        f"/atletas/{atleta_id}/editar"
    )

    resposta = client.post(
        f"/atletas/{atleta_id}/editar",
        data=dados,
        follow_redirects=True
    )

    assert resposta.status_code == 200

    atleta_atualizado = db.session.get(
        Atleta, atleta_id
    )

    assert atleta_atualizado.status == "Inativo"


# Teste 8 - Filtro por status
def test_filtrar_atletas_por_status(client):
    cadastrar_atleta(
        dados_atleta("Ana Martins", "Ativo")
    )

    cadastrar_atleta(
        dados_atleta("Lucas Almeida", "Inativo")
    )

    resposta = client.get("/atletas?status=Ativo")
    conteudo = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Ana Martins" in conteudo
    assert "Lucas Almeida" not in conteudo


# Teste 9 - Edição de atleta inexistente
def test_editar_atleta_inexistente(client):
    resposta = client.get("/atletas/999999/editar")

    assert resposta.status_code == 404


# Teste 10 - Edição com nome vazio
def test_editar_atleta_nome_vazio(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    dados = dados_atleta()
    dados["nome"] = ""
    dados["csrf_token"] = obter_csrf(
        f"/atletas/{atleta_id}/editar"
    )

    resposta = client.post(
        f"/atletas/{atleta_id}/editar",
        data=dados
    )

    assert resposta.status_code == 200

    db.session.expire_all()
    atleta_atualizado = db.session.get(Atleta, atleta_id)

    assert atleta_atualizado.nome == "Ana Martins"


# Teste 11 - Edição com data de nascimento futura
def test_editar_atleta_data_futura(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    dados = dados_atleta()
    dados["data_nascimento"] = "2999-01-01"
    dados["csrf_token"] = obter_csrf(
        f"/atletas/{atleta_id}/editar"
    )

    resposta = client.post(
        f"/atletas/{atleta_id}/editar",
        data=dados
    )

    assert resposta.status_code == 200

    db.session.expire_all()
    atleta_atualizado = db.session.get(Atleta, atleta_id)

    assert atleta_atualizado.data_nascimento == date(2000, 8, 15)


# Teste 12 - Exclusão de atleta inexistente
def test_excluir_atleta_inexistente(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    resposta = client.post(
        "/atletas/999999/excluir",
        data={
            "csrf_token": obter_csrf("/atletas")
        },
        follow_redirects=True
    )

    assert resposta.status_code == 200
    assert "Atleta excluído com sucesso!" not in resposta.get_data(
        as_text=True
    )

    db.session.expire_all()

    assert db.session.get(Atleta, atleta_id) is not None
    assert Atleta.query.count() == 1


# Teste 13 - Exclusão pelo método GET
def test_excluir_atleta_metodo_get(client):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    resposta = client.get(
        f"/atletas/{atleta_id}/excluir"
    )

    assert resposta.status_code == 405

    db.session.expire_all()

    assert db.session.get(Atleta, atleta_id) is not None


# Teste 14 - Edição com status inválido
def test_editar_atleta_status_invalido(client, obter_csrf):
    atleta = cadastrar_atleta(dados_atleta())
    atleta_id = atleta.id

    dados = dados_atleta(status="Inválido")
    dados["csrf_token"] = obter_csrf(
        f"/atletas/{atleta_id}/editar"
    )

    resposta = client.post(
        f"/atletas/{atleta_id}/editar",
        data=dados
    )

    assert resposta.status_code == 200

    db.session.expire_all()
    atleta_atualizado = db.session.get(Atleta, atleta_id)

    assert atleta_atualizado.status == "Ativo"
