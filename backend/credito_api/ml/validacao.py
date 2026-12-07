"""Validação do modelo contra os critérios de aceitação da US01.

Esta é a trava automática: a API roda esta validação toda vez que sobe, antes de
servir qualquer análise, e o PyTest usa as mesmas funções e os mesmos limites.
Assim os números ficam num lugar só e não dá para a API e o teste divergirem.

Os limites ficam aqui, no código, e não nos metadados do modelo: se ficassem no
arquivo que acompanha o modelo, quem troca o modelo poderia afrouxar a régua junto.
"""

from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd
from sklearn.metrics import balanced_accuracy_score, recall_score

from credito_api.ml.classificador import ClassificadorCredito

BOM_PAGADOR, MAU_PAGADOR = 0, 1

# Critérios de aceitação da US01 (cenários 1, 2 e 3 do notebook).
CRITERIOS_ACEITE: dict[str, float] = {
    "recall_mau_pagador": 0.70,
    "recall_bom_pagador": 0.65,
    "acuracia_balanceada": 0.70,
}


class ModeloReprovadoError(RuntimeError):
    """Lanço quando alguém tenta usar um modelo que não passou na validação."""


@dataclass(frozen=True)
class ResultadoValidacao:
    metricas: dict[str, float]
    falhas: list[str] = field(default_factory=list)

    @property
    def aprovado(self) -> bool:
        return not self.falhas

    def como_dict(self) -> dict:
        return {
            "aprovado": self.aprovado,
            "metricas": self.metricas,
            "criterios": CRITERIOS_ACEITE,
            "falhas": self.falhas,
        }


def calcular_metricas(reais: list[int], previstas: list[int]) -> dict[str, float]:
    return {
        "recall_mau_pagador": round(float(recall_score(reais, previstas, pos_label=MAU_PAGADOR)), 4),
        "recall_bom_pagador": round(float(recall_score(reais, previstas, pos_label=BOM_PAGADOR)), 4),
        "acuracia_balanceada": round(float(balanced_accuracy_score(reais, previstas)), 4),
    }


def validar(classificador: ClassificadorCredito, dados_referencia: pd.DataFrame) -> ResultadoValidacao:
    """Classifico o conjunto de referência e confiro cada critério da US01."""
    reais = dados_referencia["classe"].astype(int).tolist()
    previstas = classificador.prever_lote(dados_referencia.drop(columns="classe"))
    metricas = calcular_metricas(reais, previstas)

    falhas = [
        f"{criterio} = {metricas[criterio]:.3f}, abaixo do mínimo {minimo:.2f}"
        for criterio, minimo in CRITERIOS_ACEITE.items()
        if metricas[criterio] < minimo
    ]
    # Um modelo que responde sempre a mesma classe não serve, mesmo que passasse nas métricas.
    if len(set(previstas)) < 2:
        falhas.append("o modelo responde sempre a mesma classe")
    return ResultadoValidacao(metricas=metricas, falhas=falhas)


def validar_arquivo(classificador: ClassificadorCredito, caminho_dados: Path) -> ResultadoValidacao:
    return validar(classificador, pd.read_csv(caminho_dados))
