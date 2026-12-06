"""Teste de desempenho do modelo: a barreira contra implantar um modelo pior.

Estes são os critérios de aceitação da história US01, definidos por mim no
notebook. Os limites ficam aqui, no código do teste, e não nos metadados do
modelo: se ficassem no arquivo que acompanha o modelo, quem troca o modelo
poderia afrouxar a régua junto.

Uso o conjunto de teste exportado pelo notebook, que o modelo nunca viu no
treino. Se alguém substituir o arquivo do modelo por um que não atinja os
mínimos, o teste falha e o modelo não deve ser implantado.
"""

import pytest
from sklearn.metrics import balanced_accuracy_score, recall_score

BOM_PAGADOR, MAU_PAGADOR = 0, 1

RECALL_MINIMO_MAU_PAGADOR = 0.70
RECALL_MINIMO_BOM_PAGADOR = 0.65
ACURACIA_BALANCEADA_MINIMA = 0.70


@pytest.fixture(scope="module")
def previsoes(classificador, dados_referencia):
    reais = dados_referencia["classe"].tolist()
    previstas = classificador.prever_lote(dados_referencia.drop(columns="classe"))
    return reais, previstas


def test_recall_mau_pagador_atende_minimo(previsoes):
    """Cenário 1 da US01: o modelo reconhece pelo menos 70% dos maus pagadores."""
    reais, previstas = previsoes
    recall = recall_score(reais, previstas, pos_label=MAU_PAGADOR)
    assert recall >= RECALL_MINIMO_MAU_PAGADOR, (
        f"Recall de mau pagador {recall:.3f} abaixo do mínimo {RECALL_MINIMO_MAU_PAGADOR}"
    )


def test_recall_bom_pagador_atende_minimo(previsoes):
    """Cenário 2 da US01: o modelo reconhece pelo menos 65% dos bons pagadores."""
    reais, previstas = previsoes
    recall = recall_score(reais, previstas, pos_label=BOM_PAGADOR)
    assert recall >= RECALL_MINIMO_BOM_PAGADOR, (
        f"Recall de bom pagador {recall:.3f} abaixo do mínimo {RECALL_MINIMO_BOM_PAGADOR}"
    )


def test_acuracia_balanceada_atende_minimo(previsoes):
    """Cenário 3 da US01: acurácia balanceada de pelo menos 0,70."""
    reais, previstas = previsoes
    acuracia = balanced_accuracy_score(reais, previstas)
    assert acuracia >= ACURACIA_BALANCEADA_MINIMA, (
        f"Acurácia balanceada {acuracia:.3f} abaixo do mínimo {ACURACIA_BALANCEADA_MINIMA}"
    )


def test_modelo_nao_e_trivial(previsoes):
    """Um modelo que responde sempre a mesma classe não serve, mesmo se passasse nas métricas."""
    _, previstas = previsoes
    assert set(previstas) == {BOM_PAGADOR, MAU_PAGADOR}
