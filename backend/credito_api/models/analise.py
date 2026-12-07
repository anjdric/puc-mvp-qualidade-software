"""Entidade Analise: o registro de cada classificação feita pela API."""

from datetime import UTC, datetime
from typing import Any

from sqlalchemy import JSON, DateTime, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from credito_api.extensions import db


def _agora_utc() -> datetime:
    return datetime.now(UTC)


class Analise(db.Model):
    __tablename__ = "analises"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    criada_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_agora_utc)

    # Identificação do cliente sem dado pessoal direto (veja seguranca/pseudonimizacao.py).
    cliente_pseudonimo: Mapped[str] = mapped_column(String(64), index=True)
    cliente_nome_abreviado: Mapped[str] = mapped_column(String(100))

    # Guardo as features como JSON: são exatamente o contrato de entrada do modelo,
    # e assim a tabela não precisa mudar se o modelo passar a usar outras features.
    dados_cliente: Mapped[dict[str, Any]] = mapped_column(JSON)

    classe: Mapped[int] = mapped_column(Integer)
    rotulo: Mapped[str] = mapped_column(String(20))
    probabilidade: Mapped[float] = mapped_column(Float)

    # Rastreabilidade: registro qual versão do modelo deu este resultado.
    versao_modelo: Mapped[str] = mapped_column(String(20))
