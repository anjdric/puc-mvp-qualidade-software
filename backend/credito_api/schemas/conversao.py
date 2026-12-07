"""Schema da tabela de referência de conversão de DM para real."""

from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field


class ValorConvertido(BaseModel):
    marcos: int = Field(description="Valor em marcos alemães (DM)", examples=[2320])
    reais: Decimal = Field(description="Equivalente nominal em reais", examples=[7330.18])


class ConversaoResposta(BaseModel):
    dm_por_euro: Decimal = Field(description="Taxa fixa de adoção do euro", examples=[1.95583])
    euro_em_reais: Decimal = Field(description="Cotação do euro usada", examples=[6.1794])
    real_por_dm: Decimal = Field(description="Quanto 1 DM vale em reais", examples=[3.1595])
    data_referencia: date = Field(description="Data da cotação do euro")
    fonte: str = Field(description="De onde veio a cotação do euro")
    valores: list[ValorConvertido] = Field(description="Valores de referência do dataset convertidos")
