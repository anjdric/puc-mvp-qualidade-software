"""Schema da rota que descreve o modelo em uso."""

from pydantic import BaseModel, Field


class ValidacaoModelo(BaseModel):
    aprovado: bool = Field(description="Se o modelo passou nos critérios da US01 na subida da API")
    metricas: dict[str, float] = Field(
        description="Métricas medidas na subida, no conjunto de referência",
        examples=[{"recall_mau_pagador": 0.8, "recall_bom_pagador": 0.7143, "acuracia_balanceada": 0.7571}],
    )
    criterios: dict[str, float] = Field(description="Mínimos da US01, definidos no código da API")
    falhas: list[str] = Field(description="Critérios não atendidos; vazio quando o modelo é aprovado")


class ModeloResposta(BaseModel):
    nome: str = Field(description="Nome do artefato do modelo", examples=["modelo_credito"])
    versao: str = Field(description="Versão do modelo", examples=["1.0.0"])
    algoritmo: str = Field(description="Algoritmo escolhido no notebook", examples=["SVM"])
    hiperparametros: dict[str, str] = Field(
        description="Hiperparâmetros encontrados na otimização",
        examples=[{"kernel": "rbf", "C": "0.5", "gamma": "0.01", "escala": "StandardScaler"}],
    )
    gerado_em: str = Field(description="Data de exportação do modelo pelo notebook")
    metricas_teste: dict[str, float] = Field(
        description="Desempenho no conjunto de teste",
        examples=[{"acuracia_balanceada": 0.7571, "recall_mau_pagador": 0.8, "recall_bom_pagador": 0.7143}],
    )
    criterios_aceite: dict[str, float] = Field(
        description="Mínimos exigidos pela história US01",
        examples=[{"acuracia_balanceada": 0.7, "recall_mau_pagador": 0.7, "recall_bom_pagador": 0.65}],
    )
    features_numericas: list[str] = Field(description="Atributos numéricos que o modelo recebe")
    features_categoricas: list[str] = Field(description="Atributos categóricos que o modelo recebe")
    atributos_removidos: list[str] = Field(description="Atributos excluídos por minimização de dados")
    validacao: ValidacaoModelo = Field(description="Resultado da validação automática feita na subida da API")
