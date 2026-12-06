"""Repositório de análises.

Concentro aqui todo o acesso ao banco. O serviço não escreve SQL nem mexe na
sessão do SQLAlchemy: ele pede "salve", "liste", "busque", "remova".
"""

from sqlalchemy import select

from credito_api.extensions import db
from credito_api.models.analise import Analise


class AnaliseRepository:
    def salvar(self, analise: Analise) -> Analise:
        db.session.add(analise)
        db.session.commit()
        return analise

    def listar(self) -> list[Analise]:
        consulta = select(Analise).order_by(Analise.criada_em.desc(), Analise.id.desc())
        return list(db.session.scalars(consulta))

    def buscar_por_id(self, analise_id: int) -> Analise | None:
        return db.session.get(Analise, analise_id)

    def remover(self, analise: Analise) -> None:
        db.session.delete(analise)
        db.session.commit()
