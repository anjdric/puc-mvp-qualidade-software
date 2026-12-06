"""Pseudonimização do nome do cliente.

Eu não guardo o nome do cliente no banco. Guardo duas coisas:

- um pseudônimo HMAC-SHA256 do nome, que me deixa saber se duas análises são do
  mesmo cliente sem saber quem ele é. Sem a chave, não dá para reverter nem para
  testar nomes por força bruta, como daria com um SHA-256 simples;
- as iniciais, só para o analista reconhecer a análise na tela.

A chave fica em variável de ambiente, nunca no código nem no banco.
"""

import hashlib
import hmac
import unicodedata


class Pseudonimizador:
    def __init__(self, chave: str) -> None:
        self._chave = chave.encode("utf-8")

    def pseudonimo(self, nome: str) -> str:
        """Gero o mesmo pseudônimo para o mesmo nome, ignorando acento, caixa e espaços extras."""
        return hmac.new(self._chave, self._normalizar(nome).encode("utf-8"), hashlib.sha256).hexdigest()

    @staticmethod
    def iniciais(nome: str) -> str:
        """Transformo "Paulo Cesar Luna" em "P. C. L."."""
        return " ".join(f"{parte[0].upper()}." for parte in nome.split())

    @staticmethod
    def _normalizar(nome: str) -> str:
        sem_acento = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode("ascii")
        return " ".join(sem_acento.lower().split())
