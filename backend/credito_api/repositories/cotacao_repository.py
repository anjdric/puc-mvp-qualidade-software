"""Repositório de cotações: leio a mais recente e gravo a cotação inicial."""

from sqlalchemy import select

from credito_api.extensions import db
from credito_api.models.cotacao import Cotacao


class CotacaoRepository:
    def mais_recente(self) -> Cotacao | None:
        consulta = select(Cotacao).order_by(Cotacao.data_referencia.desc(), Cotacao.id.desc()).limit(1)
        return db.session.scalars(consulta).first()

    def salvar(self, cotacao: Cotacao) -> Cotacao:
        db.session.add(cotacao)
        db.session.commit()
        return cotacao
