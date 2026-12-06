"""Formato único de erro da API, para o front-end tratar todos do mesmo jeito."""

from pydantic import BaseModel, Field


class ErroResposta(BaseModel):
    mensagem: str = Field(examples=["Análise 42 não encontrada"])
