from app.services import cadastrar_atleta, listar_atletas


def gerar_atletas(quantidade=45):
    for numero in range(1, quantidade + 1):
        cadastrar_atleta({
            "nome": f"Atleta Teste {numero:03d}",
            "data_nascimento": "2000-08-15",
            "telefone": "(19) 90000-0000",
            "modalidade": "Natação",
            "status": "Ativo"
        })


# Teste 1 - Limite de registros na primeira página
def test_primeira_pagina(app):
    gerar_atletas()

    paginacao = listar_atletas(pagina=1)

    assert len(paginacao.items) == 20
    assert paginacao.total == 45
    assert paginacao.pages == 3
    assert paginacao.has_next is True
    assert paginacao.has_prev is False


# Teste 2 - Registros da segunda página
def test_segunda_pagina(app):
    gerar_atletas()

    paginacao = listar_atletas(pagina=2)

    assert len(paginacao.items) == 20
    assert paginacao.has_next is True
    assert paginacao.has_prev is True
    assert paginacao.items[0].nome == "Atleta Teste 021"


# Teste 3 - Registros da última página
def test_ultima_pagina(app):
    gerar_atletas()

    paginacao = listar_atletas(pagina=3)

    assert len(paginacao.items) == 5
    assert paginacao.has_next is False
    assert paginacao.has_prev is True


# Teste 4 - Página acima do limite
def test_pagina_acima_do_limite(app):
    gerar_atletas()

    paginacao = listar_atletas(pagina=4)

    assert len(paginacao.items) == 0
    assert paginacao.total == 45


# Teste 5 - Paginação sem atletas cadastrados
def test_paginacao_sem_atletas(app):
    paginacao = listar_atletas(pagina=1)

    assert paginacao.total == 0
    assert len(paginacao.items) == 0


# Teste 6 - Paginação pela rota da aplicação
def test_paginacao_rota(client):
    gerar_atletas()

    resposta = client.get("/atletas?pagina=2")
    conteudo = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Atleta Teste 021" in conteudo
    assert "Atleta Teste 040" in conteudo
    assert "Atleta Teste 001" not in conteudo
    assert "Atleta Teste 041" not in conteudo
