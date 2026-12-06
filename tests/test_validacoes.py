from datetime import date, timedelta

import pytest

from app.models import Atleta
from app.services import cadastrar_atleta


def dados_validos():
    return {
        "nome": "Ana Martins",
        "data_nascimento": "2000-08-15",
        "telefone": "(19) 90000-0000",
        "modalidade": "Natação",
        "status": "Ativo"
    }


# Teste 1 - Nome obrigatório
def test_nome_obrigatorio(app):
    dados = dados_validos()
    dados["nome"] = ""

    with pytest.raises(ValueError, match="campos obrigatórios"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0


# Teste 2 - Modalidade obrigatória
def test_modalidade_obrigatoria(app):
    dados = dados_validos()
    dados["modalidade"] = ""

    with pytest.raises(ValueError, match="campos obrigatórios"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0


# Teste 3 - Data de nascimento obrigatória
def test_data_nascimento_obrigatoria(app):
    dados = dados_validos()
    dados["data_nascimento"] = ""

    with pytest.raises(ValueError, match="campos obrigatórios"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0


# Teste 4 - Data de nascimento inválida
def test_data_nascimento_invalida(app):
    dados = dados_validos()
    dados["data_nascimento"] = "2000-02-30"

    with pytest.raises(ValueError, match="data de nascimento válida"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0


# Teste 5 - Data de nascimento futura
def test_data_nascimento_futura(app):
    dados = dados_validos()
    dados["data_nascimento"] = (
        date.today() + timedelta(days=1)
    ).isoformat()

    with pytest.raises(ValueError, match="não pode ser futura"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0


# Teste 6 - Limite de caracteres do nome
def test_nome_acima_do_limite(app):
    dados = dados_validos()
    dados["nome"] = "A" * 151

    with pytest.raises(ValueError, match="tamanho máximo"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0


# Teste 7 - Limite de caracteres da modalidade
def test_modalidade_acima_do_limite(app):
    dados = dados_validos()
    dados["modalidade"] = "A" * 101

    with pytest.raises(ValueError, match="tamanho máximo"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0


# Teste 8 - Limite de caracteres do telefone
def test_telefone_acima_do_limite(app):
    dados = dados_validos()
    dados["telefone"] = "1" * 21

    with pytest.raises(ValueError, match="até 20 caracteres"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0


# Teste 9 - Status inválido
def test_status_invalido(app):
    dados = dados_validos()
    dados["status"] = "Pendente"

    with pytest.raises(ValueError, match="Status inválido"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0


# Teste 10 - Telefone opcional
def test_telefone_opcional(app):
    dados = dados_validos()
    dados["telefone"] = ""

    atleta = cadastrar_atleta(dados)

    assert atleta.id is not None
    assert atleta.telefone is None
    assert Atleta.query.count() == 1


# Teste 11 - Nome preenchido apenas com espaços
def test_nome_apenas_espacos(app):
    dados = dados_validos()
    dados["nome"] = "   "

    with pytest.raises(ValueError, match="campos obrigatórios"):
        cadastrar_atleta(dados)

    assert Atleta.query.count() == 0
