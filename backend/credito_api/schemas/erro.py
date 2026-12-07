"""Formato único de erro da API, para o front-end tratar todos do mesmo jeito."""

from pydantic import BaseModel, Field


class ErroCampo(BaseModel):
    campo: str = Field(examples=["idade"])
    mensagem: str = Field(examples=["Input should be greater than or equal to 18"])


class ErroResposta(BaseModel):
    mensagem: str = Field(examples=["Análise 42 não encontrada"])
    erros: list[ErroCampo] = Field(default_factory=list, description="Campos inválidos, nos erros de validação")
