
from datetime import date
from app import db
from app.models import Atleta


def validar_dados(dados):
    nome = dados.get("nome", "").strip()
    telefone = dados.get("telefone", "").strip()
    modalidade = dados.get("modalidade", "").strip()
    nascimento = dados.get("data_nascimento", "")
    status = dados.get("status", "Ativo")

    if not nome or not modalidade or not nascimento:
        raise ValueError("Preencha todos os campos obrigatórios.")

    if len(nome) > 150 or len(modalidade) > 100:
        raise ValueError("O tamanho máximo dos campos foi excedido.")

    if len(telefone) > 20:
        raise ValueError("O telefone deve ter até 20 caracteres.")

    try:
        data_nascimento = date.fromisoformat(nascimento)
    except ValueError:
        raise ValueError("Informe uma data de nascimento válida.")

    if data_nascimento > date.today():
        raise ValueError("A data de nascimento não pode ser futura.")

    if status not in ["Ativo", "Inativo"]:
        raise ValueError("Status inválido.")

    return {
        "nome": nome,
        "telefone": telefone or None,
        "modalidade": modalidade,
        "data_nascimento": data_nascimento,
        "status": status
    }


def cadastrar_atleta(dados):
    dados_validados = validar_dados(dados)
    atleta = Atleta(**dados_validados)

    db.session.add(atleta)
    db.session.commit()

    return atleta


def listar_atletas(pagina=1, busca="", status=""):
    consulta = Atleta.query

    if busca:
        consulta = consulta.filter(
            Atleta.nome.ilike(f"%{busca}%")
        )

    if status:
        consulta = consulta.filter_by(status=status)

    return consulta.order_by(Atleta.nome).paginate(
        page=pagina,
        per_page=20,
        error_out=False
    )


def atualizar_atleta(atleta_id, dados):
    atleta = db.session.get(Atleta, atleta_id)

    if atleta is None:
        raise ValueError("Atleta não encontrado.")

    dados_validados = validar_dados(dados)

    for campo, valor in dados_validados.items():
        setattr(atleta, campo, valor)

    db.session.commit()

    return atleta


def excluir_atleta(atleta_id):
    atleta = db.session.get(Atleta, atleta_id)

    if atleta is None:
        raise ValueError("Atleta não encontrado.")

    db.session.delete(atleta)
    db.session.commit()


def obter_indicadores():
    return {
        "total": Atleta.query.count(),
        "ativos": Atleta.query.filter_by(status="Ativo").count(),
        "inativos": Atleta.query.filter_by(status="Inativo").count()
    }
