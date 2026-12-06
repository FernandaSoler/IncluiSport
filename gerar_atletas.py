
from datetime import date
from app import create_app, db
from app.models import Atleta

app = create_app()

modalidades = [
    "Natação",
    "Atletismo",
    "Basquete",
    "Bocha",
    "Tênis de mesa"
]

with app.app_context():

    quantidade = Atleta.query.filter(
        Atleta.nome.like("Atleta Simulado %")
    ).count()

    if quantidade > 0:
        print("Já existem atletas simulados no banco.")

    else:
        for i in range(1, 501):

            atleta = Atleta(
                nome=f"Atleta Simulado {i:03d}",
                data_nascimento=date(2000, 1, 1),
                telefone=None,
                modalidade=modalidades[(i - 1) % len(modalidades)],
                status="Inativo" if i % 5 == 0 else "Ativo"
            )

            db.session.add(atleta)

        db.session.commit()

        print("500 atletas fictícios cadastrados com sucesso!")
