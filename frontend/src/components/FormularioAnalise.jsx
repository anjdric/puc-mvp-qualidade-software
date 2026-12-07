/**
 * Formulário de nova análise. Guardo os valores num único objeto de estado,
 * que já tem o formato exato do corpo do POST /analises.
 *
 * Antes de enviar, valido tudo aqui. Se houver pendência, mostro um aviso
 * flutuante com a lista (cada item leva ao campo), marco os campos em vermelho
 * com a explicação embaixo e levo a tela até o primeiro deles.
 */
import { useState } from "react";

import { AVISO_MOEDA, SECOES_FORMULARIO, valoresIniciais } from "../constants/camposCliente";
import {
  errosDaApi,
  irParaCampo,
  rotuloDoCampo,
  validarCampo,
  validarFormulario,
} from "../validacao/validarAnalise";
import { AvisoFlutuante } from "./AvisoFlutuante";
import { Campo } from "./Campo";
import { InfoCampo } from "./InfoCampo";

// Ordem em que os campos aparecem na tela, para listar as pendências na mesma ordem.
const ORDEM_CAMPOS = ["nome_cliente", ...SECOES_FORMULARIO.flatMap((secao) => secao.campos)];

// `perfil` vem da faixa "Gerar perfil". O App troca a `key` do formulário a cada perfil
// gerado, então o formulário recomeça já preenchido com ele, sem precisar de efeito.
export function FormularioAnalise({ aoEnviar, enviando, perfil }) {
  const [valores, setValores] = useState(() =>
    perfil ? { ...valoresIniciais(), ...perfil } : valoresIniciais(),
  );
  const [erros, setErros] = useState({});
  const [avisoAberto, setAvisoAberto] = useState(false);

  const pendencias = ORDEM_CAMPOS.filter((nome) => erros[nome]);

  function alterar(nome, valor) {
    setValores((atuais) => ({ ...atuais, [nome]: valor }));
    // Se o campo já estava marcado, revalido enquanto o analista corrige:
    // a marca some assim que o valor fica certo, e o aviso fecha sozinho quando zerar.
    if (erros[nome]) {
      setErros((atuais) => {
        const { [nome]: _anterior, ...restantes } = atuais;
        const mensagem = validarCampo(nome, valor);
        return mensagem ? { ...restantes, [nome]: mensagem } : restantes;
      });
    }
  }

  function mostrarPendencias(novosErros) {
    setErros(novosErros);
    setAvisoAberto(true);
    const primeiro = ORDEM_CAMPOS.find((nome) => novosErros[nome]);
    if (primeiro) {
      irParaCampo(primeiro);
    }
  }

  async function enviar(evento) {
    evento.preventDefault();
    const dados = { ...valores, nome_cliente: valores.nome_cliente.trim() };

    const errosLocais = validarFormulario(dados);
    if (Object.keys(errosLocais).length) {
      mostrarPendencias(errosLocais);
      return;
    }

    const { sucesso, detalhes } = await aoEnviar(dados);
    if (sucesso) {
      // Depois de uma análise bem-sucedida, limpo só o nome: o analista costuma
      // simular variações do mesmo pedido mudando um ou dois campos.
      setErros({});
      alterar("nome_cliente", "");
    } else if (detalhes.length) {
      mostrarPendencias(errosDaApi(detalhes, dados));
    }
  }

  return (
    // noValidate: troco os balões nativos do navegador (que mostram um erro por vez)
    // pela minha validação, que lista todas as pendências de uma vez.
    <form id="nova-analise" className="cartao formulario" onSubmit={enviar} noValidate>
      <h2>Nova análise</h2>
      <p className="formulario__aviso">{AVISO_MOEDA}</p>

      {avisoAberto && pendencias.length > 0 && (
        <AvisoFlutuante
          titulo={
            pendencias.length === 1
              ? "1 campo precisa de ajuste"
              : `${pendencias.length} campos precisam de ajuste`
          }
          aoFechar={() => setAvisoAberto(false)}
        >
          <ul className="aviso__lista">
            {pendencias.map((nome) => (
              <li key={nome}>
                <button type="button" className="aviso__item" onClick={() => irParaCampo(nome)}>
                  <span className="aviso__campo">{rotuloDoCampo(nome)}</span>
                  <span>{erros[nome]}</span>
                </button>
              </li>
            ))}
          </ul>
        </AvisoFlutuante>
      )}

      <div className={`campo campo--largo${erros.nome_cliente ? " campo--erro" : ""}`}>
        <div className="campo__cabecalho">
          <label htmlFor="campo-nome_cliente">Nome do cliente</label>
          <InfoCampo
            id="campo-nome_cliente"
            texto="Usado só para identificar a análise na tela. Não entra no modelo e o nome completo não é gravado: viram o primeiro nome com as iniciais do resto (ex.: Maria S.) e um pseudônimo HMAC."
          />
        </div>
        <input
          id="campo-nome_cliente"
          type="text"
          maxLength={100}
          autoComplete="off"
          value={valores.nome_cliente}
          onChange={(evento) => alterar("nome_cliente", evento.target.value)}
          aria-invalid={Boolean(erros.nome_cliente)}
          aria-describedby={erros.nome_cliente ? "erro-nome ajuda-nome" : "ajuda-nome"}
        />
        {erros.nome_cliente && (
          <small id="erro-nome" className="campo__erro">
            {erros.nome_cliente}
          </small>
        )}
        <small id="ajuda-nome" className="campo__ajuda">
          O nome completo não é armazenado: a API guarda só o primeiro nome com as iniciais do resto
          (ex.: Maria S.) e um pseudônimo.
        </small>
      </div>

      {SECOES_FORMULARIO.map((secao) => (
        <fieldset key={secao.titulo} className="formulario__secao">
          <legend>{secao.titulo}</legend>
          <div className="formulario__grade">
            {secao.campos.map((nome) => (
              <Campo
                key={nome}
                nome={nome}
                valor={valores[nome]}
                erro={erros[nome]}
                aoAlterar={alterar}
              />
            ))}
          </div>
        </fieldset>
      ))}

      <button type="submit" className="botao botao--primario" disabled={enviando}>
        {enviando ? "Analisando..." : "Analisar risco"}
      </button>
    </form>
  );
}
