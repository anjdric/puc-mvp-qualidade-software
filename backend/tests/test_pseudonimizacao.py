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


def test_iniciais():
    assert Pseudonimizador.iniciais("Paulo Cesar Luna") == "P. C. L."
