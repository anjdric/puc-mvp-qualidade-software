"""Entidade Cotacao: a cotação usada para converter marcos alemães (DM) em reais.

Os valores do dataset estão em DM. Guardo a cotação no banco, com data e fonte,
para a tela mostrar uma referência em reais sem que a conversão fique escrita
no front-end e para ficar registrado de onde veio cada número.
"""

from datetime import date
from decimal import Decimal

from sqlalchemy import Date, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from credito_api.extensions import db


class Cotacao(db.Model):
    __tablename__ = "cotacoes"

    id: Mapped[int] = mapped_column(primary_key=True)

    # O marco foi substituído pelo euro a uma taxa fixa; a conversão para real passa pelo euro.
    dm_por_euro: Mapped[Decimal] = mapped_column(Numeric(10, 5))
    euro_em_reais: Mapped[Decimal] = mapped_column(Numeric(10, 4))

    data_referencia: Mapped[date] = mapped_column(Date)
    fonte: Mapped[str] = mapped_column(String(200))

    @property
    def real_por_dm(self) -> Decimal:
        return self.euro_em_reais / self.dm_por_euro
