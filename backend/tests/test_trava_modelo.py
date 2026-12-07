"""Testes da trava automática: a API valida o modelo na subida e bloqueia um modelo ruim.

Para simular alguém trocando o modelo por um pior, gero um modelo ruim com hash e
metadados coerentes (ou seja, que passaria na verificação de integridade) e subo a
API com ele. A trava tem de recusar as análises mesmo assim.
"""

import hashlib
import json

import joblib
import pandas as pd
import pytest
from sklearn.dummy import DummyClassifier

from credito_api import create_app
from credito_api.config import TesteConfig
from credito_api.ml.validacao import CRITERIOS_ACEITE, ResultadoValidacao, validar

URL_ANALISES = "/api/v1/analises"
URL_MODELO = "/api/v1/modelo"


def _exportar_modelo(tmp_path, modelo, dados_referencia):
    """Exporto um modelo como o notebook faria: arquivo joblib e metadados com o hash certo."""
    modelo.fit(dados_referencia.drop(columns="classe"), dados_referencia["classe"])
    caminho_modelo = tmp_path / "modelo_credito.joblib"
    joblib.dump(modelo, caminho_modelo)

    metadados = json.loads(TesteConfig.CAMINHO_METADADOS.read_text(encoding="utf-8"))
    metadados["sha256"] = hashlib.sha256(caminho_modelo.read_bytes()).hexdigest()
    caminho_metadados = tmp_path / "modelo_credito.metadata.json"
    caminho_metadados.write_text(json.dumps(metadados), encoding="utf-8")
    return {"CAMINHO_MODELO": caminho_modelo, "CAMINHO_METADADOS": caminho_metadados}


@pytest.fixture()
def app_com_modelo_ruim(tmp_path, dados_referencia):
    # Um modelo que aprova todo mundo: 70% de acurácia, mas recall de mau pagador zero.
    caminhos = _exportar_modelo(tmp_path, DummyClassifier(strategy="most_frequent"), dados_referencia)
    return create_app("teste", **caminhos)


def test_modelo_bom_e_aprovado_na_subida(cliente_http):
    validacao = cliente_http.get(URL_MODELO).get_json()["validacao"]
    assert validacao["aprovado"] is True
    assert validacao["falhas"] == []
    assert validacao["criterios"] == CRITERIOS_ACEITE


def test_modelo_ruim_e_bloqueado_na_subida(app_com_modelo_ruim, analise_valida):
    cliente = app_com_modelo_ruim.test_client()

    validacao = cliente.get(URL_MODELO).get_json()["validacao"]
    assert validacao["aprovado"] is False
    assert any("recall_mau_pagador" in falha for falha in validacao["falhas"])

    resposta = cliente.post(URL_ANALISES, json=analise_valida)
    assert resposta.status_code == 503
    assert "critérios de aceitação" in resposta.get_json()["mensagem"]
    assert cliente.get(URL_ANALISES).get_json()["total"] == 0, "Nenhuma análise pode ser gravada"


def test_modelo_sem_dados_de_referencia_e_bloqueado(tmp_path, analise_valida):
    app = create_app("teste", CAMINHO_DADOS_REFERENCIA=tmp_path / "nao_existe.csv")
    resposta = app.test_client().post(URL_ANALISES, json=analise_valida)
    assert resposta.status_code == 503


def test_modelo_que_responde_sempre_a_mesma_classe_e_reprovado(dados_referencia):
    class SempreMau:
        def prever_lote(self, dados: pd.DataFrame) -> list[int]:
            return [1] * len(dados)

    resultado = validar(SempreMau(), dados_referencia)
    assert not resultado.aprovado
    assert "o modelo responde sempre a mesma classe" in resultado.falhas


def test_resultado_sem_falhas_e_aprovado():
    assert ResultadoValidacao(metricas={}).aprovado
    assert not ResultadoValidacao(metricas={}, falhas=["x"]).aprovado
