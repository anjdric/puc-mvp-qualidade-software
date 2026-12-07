import pytest

from credito_api.seguranca.pseudonimizacao import Pseudonimizador

pseudonimizador = Pseudonimizador("chave-de-teste-com-mais-de-32-caracteres")


def test_mesmo_nome_gera_mesmo_pseudonimo_ignorando_acento_e_caixa():
    assert pseudonimizador.pseudonimo("José  da Silva") == pseudonimizador.pseudonimo("jose da silva")


def test_pseudonimo_nao_contem_o_nome():
    pseudonimo = pseudonimizador.pseudonimo("Maria")
    assert "maria" not in pseudonimo.lower()
    assert len(pseudonimo) == 64


def test_chaves_diferentes_geram_pseudonimos_diferentes():
    outro = Pseudonimizador("outra-chave-de-teste-com-mais-de-32-caracteres")
    assert outro.pseudonimo("Maria") != pseudonimizador.pseudonimo("Maria")


@pytest.mark.parametrize(
    ("nome", "esperado"),
    [
        ("Paulo Vitor", "Paulo V."),
        ("Paulo Cesar Luna", "Paulo C. L."),
        ("Maria da Silva", "Maria S."),
        ("João dos Santos e Souza", "João S. S."),
        ("ana  de  oliveira", "Ana O."),
        ("Paulo", "Paulo"),
    ],
)
def test_nome_abreviado_mantem_o_primeiro_nome_e_abrevia_o_resto(nome, esperado):
    assert Pseudonimizador.nome_abreviado(nome) == esperado
