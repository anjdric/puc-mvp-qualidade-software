"""Fixtures compartilhadas pelos testes.

Todos os testes usam a configuração de teste: banco SQLite em memória e uma
chave de pseudonimização que só existe aqui.
"""

from pathlib import Path

import pandas as pd
import pytest

from credito_api import create_app
from credito_api.config import TesteConfig
from credito_api.ml.classificador import ClassificadorCredito

PASTA_DADOS = Path(__file__).parent / "dados"


@pytest.fixture(scope="session")
def classificador() -> ClassificadorCredito:
    """Carrego o modelo uma vez para a sessão inteira de testes."""
    return ClassificadorCredito(TesteConfig.CAMINHO_MODELO, TesteConfig.CAMINHO_METADADOS)


@pytest.fixture(scope="session")
def dados_referencia() -> pd.DataFrame:
    """Conjunto de teste exportado pelo notebook: clientes que o modelo nunca viu no treino."""
    return pd.read_csv(PASTA_DADOS / "dados_teste_referencia.csv")


@pytest.fixture()
def app():
    return create_app("teste")


@pytest.fixture()
def cliente_http(app):
    return app.test_client()


@pytest.fixture()
def analise_valida() -> dict:
    return {
        "nome_cliente": "Maria da Silva",
        "duracao_meses": 24,
        "valor_credito": 4000,
        "taxa_parcela": 3,
        "tempo_residencia": 2,
        "idade": 35,
        "qtd_creditos": 1,
        "qtd_dependentes": 1,
        "status_conta": "sem_conta",
        "historico_credito": "em_dia",
        "finalidade": "carro_usado",
        "poupanca": "ate_100",
        "tempo_emprego": "1_a_4_anos",
        "outros_devedores": "nenhum",
        "patrimonio": "carro_ou_outros",
        "outros_parcelamentos": "nenhum",
        "moradia": "propria",
        "profissao": "qualificado",
    }
