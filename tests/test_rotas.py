def test_pagina_inicial(client):
    resposta = client.get("/")

    assert resposta.status_code == 200
    assert "IncluiSport" in resposta.get_data(as_text=True)


def test_pagina_atletas(client):
    resposta = client.get("/atletas")

    assert resposta.status_code == 200


def test_pagina_cadastro(client):
    resposta = client.get("/atletas/cadastrar")

    assert resposta.status_code == 200


def test_pagina_inexistente(client):
    resposta = client.get("/pagina-inexistente")

    assert resposta.status_code == 404
