"""Schemas de entrada e saída das rotas de análise.

Os schemas pydantic fazem dois trabalhos: validam a requisição antes de ela
chegar ao serviço (tipo, intervalo e categoria permitida) e geram a documentação
OpenAPI. Por isso cada campo tem descrição e exemplo.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from credito_api.schemas.categorias import (
    Finalidade,
    HistoricoCredito,
    Moradia,
    OutrosDevedores,
    OutrosParcelamentos,
    Patrimonio,
    Poupanca,
    Profissao,
    StatusConta,
    TempoEmprego,
)


class DadosCliente(BaseModel):
    """As 17 features que o modelo usa. Os limites cobrem a faixa do dataset com folga."""

    model_config = ConfigDict(extra="forbid")

    duracao_meses: int = Field(ge=1, le=120, description="Prazo do empréstimo, em meses", examples=[24])
    valor_credito: int = Field(
        ge=100,
        le=100_000,
        description="Valor solicitado (marcos alemães, como no dataset)",
        examples=[4000],
    )
    taxa_parcela: int = Field(
        ge=1,
        le=4,
        description="Peso da parcela na renda disponível, de 1 (baixo) a 4 (alto)",
        examples=[3],
    )
    tempo_residencia: int = Field(
        ge=1,
        le=4,
        description="Tempo na residência atual, de 1 (pouco) a 4 (muito)",
        examples=[2],
    )
    idade: int = Field(ge=18, le=100, description="Idade do cliente, em anos", examples=[35])
    qtd_creditos: int = Field(
        ge=1,
        le=10,
        description="Créditos que o cliente já tem neste banco, contando este",
        examples=[1],
    )
    qtd_dependentes: int = Field(
        ge=0,
        le=10,
        description="Pessoas que dependem financeiramente do cliente",
        examples=[1],
    )

    status_conta: StatusConta = Field(description="Saldo da conta corrente", examples=["sem_conta"])
    historico_credito: HistoricoCredito = Field(description="Histórico de pagamento de créditos", examples=["em_dia"])
    finalidade: Finalidade = Field(description="Finalidade do empréstimo", examples=["carro_usado"])
    poupanca: Poupanca = Field(description="Saldo em poupança ou aplicações", examples=["ate_100"])
    tempo_emprego: TempoEmprego = Field(description="Tempo no emprego atual", examples=["1_a_4_anos"])
    outros_devedores: OutrosDevedores = Field(description="Outros devedores ou garantidores", examples=["nenhum"])
    patrimonio: Patrimonio = Field(description="Principal patrimônio do cliente", examples=["carro_ou_outros"])
    outros_parcelamentos: OutrosParcelamentos = Field(
        description="Outros parcelamentos em andamento",
        examples=["nenhum"],
    )
    moradia: Moradia = Field(description="Situação de moradia", examples=["propria"])
    profissao: Profissao = Field(description="Qualificação profissional", examples=["qualificado"])


class AnaliseEntrada(DadosCliente):
    """Corpo do POST /analises: o nome do cliente mais as features do modelo."""

    nome_cliente: str = Field(
        min_length=2,
        max_length=100,
        pattern=r"^[^\W\d_]+(?:[ '\-][^\W\d_]+)*$",
        description="Nome do cliente. Não é armazenado: vira pseudônimo e nome abreviado",
        examples=["Maria da Silva"],
    )

    def dados_do_modelo(self) -> dict:
        """Separo o que vai para o modelo do que é só identificação."""
        return self.model_dump(exclude={"nome_cliente"})


class AnalisePath(BaseModel):
    analise_id: int = Field(ge=1, description="Identificador da análise")


class AnaliseResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(description="Identificador da análise", examples=[1])
    criada_em: datetime = Field(description="Data e hora da análise (UTC)")
    cliente_nome_abreviado: str = Field(description="Primeiro nome e iniciais do resto do nome", examples=["Maria S."])
    dados_cliente: DadosCliente
    classe: int = Field(description="0 = bom pagador (baixo risco), 1 = mau pagador (alto risco)", examples=[0])
    rotulo: str = Field(description="Rótulo da classe prevista", examples=["bom_pagador"])
    probabilidade: float = Field(description="Confiança do modelo na classe prevista, de 0 a 1", examples=[0.86])
    versao_modelo: str = Field(description="Versão do modelo que fez a classificação", examples=["1.0.0"])


class ListaAnalisesResposta(BaseModel):
    total: int = Field(description="Quantidade de análises", examples=[1])
    analises: list[AnaliseResposta]
