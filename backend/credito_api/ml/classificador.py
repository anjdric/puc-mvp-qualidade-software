"""Adaptador do modelo de machine learning.

Esta é a única parte do back-end que conhece scikit-learn e joblib. O resto da
aplicação só enxerga a classe `ClassificadorCredito` e o resultado `Predicao`.
Se um dia eu trocar o modelo por outro formato (ONNX, por exemplo), só este
arquivo muda.

O arquivo do modelo é o pipeline completo exportado pelo notebook, com o
pré-processamento embutido. Por isso eu envio os dados brutos, exatamente com os
rótulos do contrato, e não repito nenhuma transformação aqui.
"""

import hashlib
import json
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import joblib
import pandas as pd
import sklearn

logger = logging.getLogger(__name__)


class ModeloInvalidoError(RuntimeError):
    """Lanço quando o arquivo do modelo não confere com os metadados."""


@dataclass(frozen=True)
class Predicao:
    """Resultado de uma classificação, sem nenhum tipo do scikit-learn vazando."""

    classe: int
    rotulo: str
    probabilidade: float


class ClassificadorCredito:
    """Carrega o modelo uma única vez e responde às predições."""

    def __init__(self, caminho_modelo: Path, caminho_metadados: Path) -> None:
        self._metadados = self._ler_metadados(caminho_metadados)
        self._verificar_integridade(caminho_modelo)
        self._avisar_se_versao_divergir()

        # O joblib executa código ao desserializar. Por isso eu só carrego depois
        # de conferir o hash, e só arquivos que vêm do próprio repositório.
        self._pipeline = joblib.load(caminho_modelo)
        self._features = self._metadados["features_numericas"] + self._metadados["features_categoricas"]
        self._rotulos = {int(classe): rotulo for classe, rotulo in self._metadados["classes"].items()}
        logger.info("Modelo carregado: %s v%s", self._metadados["algoritmo"], self._metadados["versao"])

    @property
    def metadados(self) -> dict[str, Any]:
        return self._metadados

    @property
    def features(self) -> list[str]:
        return list(self._features)

    def prever(self, dados_cliente: dict[str, Any]) -> Predicao:
        """Classifica um único cliente."""
        entrada = self._montar_entrada(pd.DataFrame([dados_cliente]))
        classe = int(self._pipeline.predict(entrada)[0])
        probabilidades = self._pipeline.predict_proba(entrada)[0]
        return Predicao(
            classe=classe,
            rotulo=self._rotulos[classe],
            probabilidade=round(float(probabilidades[classe]), 4),
        )

    def prever_lote(self, dados: pd.DataFrame) -> list[int]:
        """Classifica vários clientes de uma vez. É o que o teste de desempenho usa."""
        return [int(classe) for classe in self._pipeline.predict(self._montar_entrada(dados))]

    def _montar_entrada(self, dados: pd.DataFrame) -> pd.DataFrame:
        # Garanto a mesma ordem de colunas do treino. Se faltar alguma feature,
        # prefiro falhar aqui com uma mensagem clara a deixar o pipeline errar.
        faltando = set(self._features) - set(dados.columns)
        if faltando:
            raise ValueError(f"Features ausentes na entrada: {sorted(faltando)}")
        return dados[self._features]

    @staticmethod
    def _ler_metadados(caminho: Path) -> dict[str, Any]:
        with open(caminho, encoding="utf-8") as arquivo:
            return json.load(arquivo)

    def _verificar_integridade(self, caminho_modelo: Path) -> None:
        hash_atual = hashlib.sha256(Path(caminho_modelo).read_bytes()).hexdigest()
        if hash_atual != self._metadados["sha256"]:
            raise ModeloInvalidoError(
                "O hash SHA-256 do modelo não confere com o registrado nos metadados. "
                "Exporte o modelo e os metadados juntos, pelo notebook."
            )

    def _avisar_se_versao_divergir(self) -> None:
        versao_treino = self._metadados["scikit_learn"]
        if versao_treino != sklearn.__version__:
            logger.warning(
                "Modelo treinado com scikit-learn %s, mas o ambiente tem %s. Fixe a mesma versão no requirements.txt.",
                versao_treino,
                sklearn.__version__,
            )
