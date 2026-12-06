
from app import db
from datetime import datetime, timezone


class Atleta(db.Model):
    __tablename__ = "atletas"

    id = db.Column(db.Integer, primary_key=True)

    nome = db.Column(db.String(150), nullable=False)

    data_nascimento = db.Column(db.Date, nullable=False)

    telefone = db.Column(db.String(20), nullable=True)

    modalidade = db.Column(db.String(100), nullable=False)

    status = db.Column(
        db.String(20),
        nullable=False,
        default="Ativo"
    )

    data_cadastro = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    def __repr__(self):
        return f"<Atleta {self.nome}>"
