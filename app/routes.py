from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from app import db
from app.models import Atleta
from app.services import (
    cadastrar_atleta,
    listar_atletas,
    atualizar_atleta,
    excluir_atleta,
    obter_indicadores
)

main = Blueprint("main", __name__)


@main.route("/")
def index():
    indicadores = obter_indicadores()

    return render_template(
        "index.html",
        indicadores=indicadores
    )


@main.route("/atletas")
def atletas():
    pagina = request.args.get("pagina", 1, type=int)
    busca = request.args.get("busca", "")
    status = request.args.get("status", "")

    paginacao = listar_atletas(
        pagina=max(1, pagina),
        busca=busca,
        status=status
    )

    return render_template(
        "atletas.html",
        paginacao=paginacao,
        busca=busca,
        status=status
    )


@main.route("/atletas/cadastrar", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        try:
            cadastrar_atleta(request.form)

            flash(
                "Atleta cadastrado com sucesso!",
                "success"
            )

            return redirect(url_for("main.atletas"))

        except ValueError as erro:
            flash(str(erro), "error")

    return render_template(
        "cadastro.html",
        atleta=None
    )


@main.route("/atletas/<int:atleta_id>/editar",
            methods=["GET", "POST"])
def editar(atleta_id):
    atleta = db.get_or_404(Atleta, atleta_id)

    if request.method == "POST":
        try:
            atualizar_atleta(atleta_id, request.form)

            flash(
                "Cadastro atualizado com sucesso!",
                "success"
            )

            return redirect(url_for("main.atletas"))

        except ValueError as erro:
            flash(str(erro), "error")

    return render_template(
        "cadastro.html",
        atleta=atleta
    )


@main.route("/atletas/<int:atleta_id>/excluir",
            methods=["POST"])
def excluir(atleta_id):
    try:
        excluir_atleta(atleta_id)

        flash(
            "Atleta excluído com sucesso!",
            "success"
        )

    except ValueError as erro:
        flash(str(erro), "error")

    return redirect(url_for("main.atletas"))