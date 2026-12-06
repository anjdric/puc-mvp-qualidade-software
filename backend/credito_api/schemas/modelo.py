"""Schema da rota que descreve o modelo em uso."""

from pydantic import BaseModel, Field


class ModeloResposta(BaseModel):
    nome: str = Field(examples=["modelo_credito"])
    versao: str = Field(examples=["1.0.0"])
    algoritmo: str = Field(examples=["SVM"])
    hiperparametros: dict[str, str]
    gerado_em: str = Field(description="Data de exportação do modelo pelo notebook")
    metricas_teste: dict[str, float] = Field(description="Desempenho no conjunto de teste")
    criterios_aceite: dict[str, float] = Field(description="Mínimos exigidos pela história US01")
    features_numericas: list[str]
    features_categoricas: list[str]
    atributos_removidos: list[str] = Field(description="Atributos excluídos por minimização de dados")
