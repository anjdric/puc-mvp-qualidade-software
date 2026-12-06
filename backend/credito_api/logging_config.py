"""Configuração de log da API.

Regra que eu sigo em todo o projeto: log nunca leva dado pessoal. Registro o id
da análise, a classe prevista e a versão do modelo, nunca o nome ou os dados do cliente.
"""

import logging.config


def configurar_logging(nivel: str = "INFO") -> None:
    logging.config.dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {"padrao": {"format": "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"}},
            "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "padrao"}},
            "root": {"level": nivel, "handlers": ["console"]},
        }
    )
