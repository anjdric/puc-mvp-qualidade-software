"""Teste de desempenho do modelo: a barreira contra implantar um modelo pior.

Estes são os critérios de aceitação da história US01, definidos no notebook.
Os limites e o cálculo das métricas vêm de `credito_api.ml.validacao`, o mesmo
módulo que a API usa para validar o modelo toda vez que sobe. Assim o teste, a
API e o CI medem com a mesma régua.

Uso o conjunto de teste exportado pelo notebook, que o modelo nunca viu no
treino. Se alguém substituir o arquivo do modelo por um que não atinja os
mínimos, o teste falha no CI e a API se recusa a usar o modelo.
"""

import pytest

from credito_api.ml.validacao import CRITERIOS_ACEITE, validar


@pytest.fixture(scope="module")
def resultado(classificador, dados_referencia):
    return validar(classificador, dados_referencia)


@pytest.mark.parametrize("criterio", list(CRITERIOS_ACEITE))
def test_criterio_da_us01_atende_minimo(resultado, criterio):
    """Cenários 1, 2 e 3 da US01: recall de mau pagador, recall de bom pagador e acurácia balanceada."""
    minimo = CRITERIOS_ACEITE[criterio]
    assert resultado.metricas[criterio] >= minimo, (
        f"{criterio} = {resultado.metricas[criterio]:.3f}, abaixo do mínimo {minimo}"
    )


def test_modelo_aprovado_e_nao_trivial(resultado):
    """Um modelo que responde sempre a mesma classe não serve, mesmo se passasse nas métricas."""
    assert resultado.aprovado, resultado.falhas
