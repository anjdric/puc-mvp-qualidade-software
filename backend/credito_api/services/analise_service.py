"""Serviço de análise de crédito: a regra de negócio da aplicação.

O serviço orquestra três colaboradores que recebe prontos no construtor
(injeção de dependência): o classificador, o repositório e o pseudonimizador.
Ele não sabe nada de HTTP nem de pydantic, e por isso dá para testá-lo sem subir
a API e reutilizá-lo em outra interface, como um script em lote.
"""

import logging
from typing import Any

from credito_api.ml.classificador import ClassificadorCredito
from credito_api.ml.validacao import ModeloReprovadoError, ResultadoValidacao
from credito_api.models.analise import Analise
from credito_api.repositories.analise_repository import AnaliseRepository
from credito_api.seguranca.pseudonimizacao import Pseudonimizador

logger = logging.getLogger(__name__)


class AnaliseNaoEncontradaError(LookupError):
    def __init__(self, analise_id: int) -> None:
        super().__init__(f"Análise {analise_id} não encontrada")
        self.analise_id = analise_id


class AnaliseService:
    def __init__(
        self,
        classificador: ClassificadorCredito,
        repositorio: AnaliseRepository,
        pseudonimizador: Pseudonimizador,
        validacao: ResultadoValidacao,
    ) -> None:
        self._classificador = classificador
        self._repositorio = repositorio
        self._pseudonimizador = pseudonimizador
        self._validacao = validacao

    def analisar(self, nome_cliente: str, dados_cliente: dict[str, Any]) -> Analise:
        """Classifico o cliente, registro a análise e devolvo o registro salvo."""
        # Trava automática: um modelo reprovado na validação da subida não classifica ninguém.
        if not self._validacao.aprovado:
            raise ModeloReprovadoError(
                "O modelo carregado não atende os critérios de aceitação da US01 e foi bloqueado: "
                + "; ".join(self._validacao.falhas)
            )
        predicao = self._classificador.prever(dados_cliente)

        analise = Analise(
            cliente_pseudonimo=self._pseudonimizador.pseudonimo(nome_cliente),
            cliente_nome_abreviado=self._pseudonimizador.nome_abreviado(nome_cliente),
            dados_cliente=dados_cliente,
            classe=predicao.classe,
            rotulo=predicao.rotulo,
            probabilidade=predicao.probabilidade,
            versao_modelo=self._classificador.metadados["versao"],
        )
        self._repositorio.salvar(analise)

        # Repare que o log não tem nome nem dados do cliente.
        logger.info("Análise %s registrada: %s (%.0f%%)", analise.id, analise.rotulo, analise.probabilidade * 100)
        return analise

    def listar(self) -> list[Analise]:
        return self._repositorio.listar()

    def buscar(self, analise_id: int) -> Analise:
        analise = self._repositorio.buscar_por_id(analise_id)
        if analise is None:
            raise AnaliseNaoEncontradaError(analise_id)
        return analise

    def remover(self, analise_id: int) -> None:
        self._repositorio.remover(self.buscar(analise_id))
        logger.info("Análise %s removida", analise_id)

    def informacoes_modelo(self) -> dict[str, Any]:
        return {**self._classificador.metadados, "validacao": self._validacao.como_dict()}
