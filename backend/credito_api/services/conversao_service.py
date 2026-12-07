"""Serviço de conversão de DM para real, só para referência na tela.

A conversão é nominal: DM -> euro pela taxa fixa da adoção do euro e euro -> real
pela cotação registrada. Ela não corrige a inflação desde 1994, então serve para
o analista ter noção de grandeza, não para dizer quanto o crédito valeria hoje.
"""

from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from credito_api.models.cotacao import Cotacao
from credito_api.repositories.cotacao_repository import CotacaoRepository

# Taxa irrevogável fixada pelo Conselho da União Europeia em 31/12/1998.
DM_POR_EURO = Decimal("1.95583")

# Cotação gravada na primeira subida da API. Para atualizar, registro uma cotação nova no banco.
COTACAO_INICIAL = {
    "euro_em_reais": Decimal("6.1794"),
    "data_referencia": date(2026, 12, 4),
    "fonte": "Euro comercial (venda) em 04/12/2026, Remessa Online",
}

# Valores de referência tirados do próprio dataset: mínimo, mediana, máximo e alguns intermediários.
VALORES_REFERENCIA_DM = (250, 1_000, 2_320, 5_000, 10_000, 18_424)


class CotacaoIndisponivelError(LookupError):
    def __init__(self) -> None:
        super().__init__("Nenhuma cotação registrada")


class ConversaoService:
    def __init__(self, repositorio: CotacaoRepository) -> None:
        self._repositorio = repositorio

    def garantir_cotacao_inicial(self) -> None:
        """Gravo a cotação inicial se o banco ainda não tiver nenhuma."""
        if self._repositorio.mais_recente() is None:
            self._repositorio.salvar(Cotacao(dm_por_euro=DM_POR_EURO, **COTACAO_INICIAL))

    def tabela_de_referencia(self) -> dict:
        cotacao = self._repositorio.mais_recente()
        if cotacao is None:
            raise CotacaoIndisponivelError()

        real_por_dm = cotacao.real_por_dm
        return {
            "dm_por_euro": cotacao.dm_por_euro,
            "euro_em_reais": cotacao.euro_em_reais,
            "real_por_dm": _centavos(real_por_dm, casas="0.0001"),
            "data_referencia": cotacao.data_referencia,
            "fonte": cotacao.fonte,
            "valores": [
                {"marcos": marcos, "reais": _centavos(real_por_dm * marcos)} for marcos in VALORES_REFERENCIA_DM
            ],
        }


def _centavos(valor: Decimal, casas: str = "0.01") -> Decimal:
    return valor.quantize(Decimal(casas), rounding=ROUND_HALF_UP)
