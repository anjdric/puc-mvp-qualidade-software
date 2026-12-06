"""Testes do contrato entre o modelo exportado e a API.

Eles me protegem dos erros que aparecem quando o modelo é trocado: arquivo
corrompido, categoria nova que a API não aceita, versão incompatível do scikit-learn.
"""

import shutil
import typing

import pytest
import sklearn

from credito_api.config import TesteConfig
from credito_api.ml.classificador import ClassificadorCredito, ModeloInvalidoError
from credito_api.schemas.analise import DadosCliente


def test_schema_aceita_exatamente_as_categorias_do_modelo(classificador):
    categorias_modelo = classificador.metadados["categorias"]
    for feature, valores in categorias_modelo.items():
        valores_schema = typing.get_args(DadosCliente.model_fields[feature].annotation)
        assert sorted(valores_schema) == sorted(valores), f"Categorias divergentes em '{feature}'"


def test_schema_tem_exatamente_as_features_do_modelo(classificador):
    assert set(DadosCliente.model_fields) == set(classificador.features)


def test_versao_do_scikit_learn_e_a_mesma_do_treino(classificador):
    assert sklearn.__version__ == classificador.metadados["scikit_learn"], (
        "Fixe no requirements.txt a versão do scikit-learn usada para exportar o modelo"
    )


def test_modelo_com_hash_divergente_nao_e_carregado(tmp_path):
    copia = tmp_path / "modelo_credito.joblib"
    shutil.copy(TesteConfig.CAMINHO_MODELO, copia)
    with open(copia, "ab") as arquivo:
        arquivo.write(b"adulterado")

    with pytest.raises(ModeloInvalidoError):
        ClassificadorCredito(copia, TesteConfig.CAMINHO_METADADOS)


def test_predicao_retorna_classe_rotulo_e_probabilidade(classificador, analise_valida):
    dados = {chave: valor for chave, valor in analise_valida.items() if chave != "nome_cliente"}
    predicao = classificador.prever(dados)

    assert predicao.classe in (0, 1)
    assert predicao.rotulo == classificador.metadados["classes"][str(predicao.classe)]
    assert 0.5 <= predicao.probabilidade <= 1.0
