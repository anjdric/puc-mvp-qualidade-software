"""Configuração da API por ambiente.

Eu leio tudo o que é sensível ou muda entre ambientes de variáveis de ambiente.
Nada de segredo escrito no código: se a chave de pseudonimização não estiver
definida, a aplicação nem sobe, e o erro diz exatamente o que falta.
"""

import os
from pathlib import Path

PASTA_PACOTE = Path(__file__).resolve().parent
PASTA_BACKEND = PASTA_PACOTE.parent
PASTA_ARTEFATOS = PASTA_PACOTE / "ml" / "artefatos"


class ConfiguracaoInvalidaError(RuntimeError):
    """Lanço este erro quando falta uma configuração obrigatória."""


def _lista_de_origens(valor: str) -> list[str]:
    return [origem.strip() for origem in valor.split(",") if origem.strip()]


class Config:
    """Configuração base, compartilhada por todos os ambientes."""

    TESTING = False

    # Banco SQLite dentro de backend/instance, que fica fora do controle de versão.
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", f"sqlite:///{PASTA_BACKEND / 'instance' / 'analises.sqlite3'}")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Só libero o CORS para a origem do front-end (Vite usa a porta 5173).
    CORS_ORIGENS = _lista_de_origens(os.getenv("CORS_ORIGENS", "http://localhost:5173"))

    # Chave do HMAC que transforma o nome do cliente em pseudônimo.
    CHAVE_PSEUDONIMIZACAO = os.getenv("CHAVE_PSEUDONIMIZACAO", "")

    CAMINHO_MODELO = Path(os.getenv("CAMINHO_MODELO", PASTA_ARTEFATOS / "modelo_credito.joblib"))
    CAMINHO_METADADOS = Path(os.getenv("CAMINHO_METADADOS", PASTA_ARTEFATOS / "modelo_credito.metadata.json"))

    # Conjunto de referência (o teste do notebook) que a API usa na subida para validar
    # o modelo contra os critérios da US01. É o mesmo arquivo que o PyTest usa.
    CAMINHO_DADOS_REFERENCIA = Path(
        os.getenv("CAMINHO_DADOS_REFERENCIA", PASTA_BACKEND / "tests" / "dados" / "dados_teste_referencia.csv")
    )

    @classmethod
    def validar(cls, config: dict) -> None:
        """Confiro, na subida, as configurações sem as quais a API não pode rodar."""
        if len(config.get("CHAVE_PSEUDONIMIZACAO", "")) < 32:
            raise ConfiguracaoInvalidaError(
                "Defina CHAVE_PSEUDONIMIZACAO com pelo menos 32 caracteres no arquivo .env "
                "(veja o .env.example). Para gerar uma: "
                'python -c "import secrets; print(secrets.token_hex(32))"'
            )


class DesenvolvimentoConfig(Config):
    DEBUG = True


class ProducaoConfig(Config):
    DEBUG = False


class TesteConfig(Config):
    """Nos testes eu uso banco em memória e uma chave fixa, que só existe aqui."""

    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    CHAVE_PSEUDONIMIZACAO = "chave-de-teste-com-mais-de-32-caracteres"


CONFIGURACOES = {
    "desenvolvimento": DesenvolvimentoConfig,
    "producao": ProducaoConfig,
    "teste": TesteConfig,
}
