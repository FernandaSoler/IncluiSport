from app.services import (
    cadastrar_atleta,
    atualizar_atleta,
    excluir_atleta,
    obter_indicadores
)


def dados_atleta(nome="Ana Martins", status="Ativo"):
    return {
        "nome": nome,
        "data_nascimento": "2000-08-15",
        "telefone": "(19) 90000-0000",
        "modalidade": "Natação",
        "status": status
    }


# Teste 1 - Indicadores com banco vazio
def test_indicadores_iniciais(app):
    indicadores = obter_indicadores()

    assert indicadores["total"] == 0
    assert indicadores["ativos"] == 0
    assert indicadores["inativos"] == 0


# Teste 2 - Cadastro de atleta ativo
def test_indicadores_atleta_ativo(app):
    cadastrar_atleta(dados_atleta())

    indicadores = obter_indicadores()

    assert indicadores["total"] == 1
    assert indicadores["ativos"] == 1
    assert indicadores["inativos"] == 0


# Teste 3 - Cadastro de atleta inativo
def test_indicadores_atleta_inativo(app):
    cadastrar_atleta(
        dados_atleta(status="Inativo")
    )

    indicadores = obter_indicadores()

    assert indicadores["total"] == 1
    assert indicadores["ativos"] == 0
    assert indicadores["inativos"] == 1


# Teste 4 - Inativação de atleta
def test_indicadores_apos_inativacao(app):
    atleta = cadastrar_atleta(dados_atleta())

    atualizar_atleta(
        atleta.id,
        dados_atleta(status="Inativo")
    )

    indicadores = obter_indicadores()

    assert indicadores["total"] == 1
    assert indicadores["ativos"] == 0
    assert indicadores["inativos"] == 1


# Teste 5 - Reativação de atleta
def test_indicadores_apos_reativacao(app):
    atleta = cadastrar_atleta(
        dados_atleta(status="Inativo")
    )

    atualizar_atleta(
        atleta.id,
        dados_atleta(status="Ativo")
    )

    indicadores = obter_indicadores()

    assert indicadores["total"] == 1
    assert indicadores["ativos"] == 1
    assert indicadores["inativos"] == 0


# Teste 6 - Exclusão de atleta
def test_indicadores_apos_exclusao(app):
    atleta = cadastrar_atleta(dados_atleta())

    excluir_atleta(atleta.id)

    indicadores = obter_indicadores()

    assert indicadores["total"] == 0
    assert indicadores["ativos"] == 0
    assert indicadores["inativos"] == 0


# Teste 7 - Indicadores com múltiplos atletas
def test_indicadores_multiplos_atletas(app):
    cadastrar_atleta(
        dados_atleta("Ana Martins", "Ativo")
    )

    cadastrar_atleta(
        dados_atleta("Lucas Almeida", "Ativo")
    )

    cadastrar_atleta(
        dados_atleta("Mariana Silva", "Inativo")
    )

    indicadores = obter_indicadores()

    assert indicadores["total"] == 3
    assert indicadores["ativos"] == 2
    assert indicadores["inativos"] == 1

    assert indicadores["total"] == (
        indicadores["ativos"] +
        indicadores["inativos"]
    )
