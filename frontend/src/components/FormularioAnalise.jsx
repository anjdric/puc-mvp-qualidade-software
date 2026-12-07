/**
 * Formulário de nova análise. Guardo os valores num único objeto de estado,
 * que já tem o formato exato do corpo do POST /analises.
 */
import { useState } from "react";

import { SECOES_FORMULARIO, valoresIniciais } from "../constants/camposCliente";
import { Campo } from "./Campo";

export function FormularioAnalise({ aoEnviar, enviando }) {
  const [valores, setValores] = useState(valoresIniciais);

  function alterar(nome, valor) {
    setValores((atuais) => ({ ...atuais, [nome]: valor }));
  }

  async function enviar(evento) {
    evento.preventDefault();
    const sucesso = await aoEnviar({ ...valores, nome_cliente: valores.nome_cliente.trim() });
    // Depois de uma análise bem-sucedida, limpo só o nome: o analista costuma
    // simular variações do mesmo pedido mudando um ou dois campos.
    if (sucesso) {
      alterar("nome_cliente", "");
    }
  }

  return (
    <form className="cartao formulario" onSubmit={enviar}>
      <h2>Nova análise</h2>

      <div className="campo campo--largo">
        <label htmlFor="campo-nome_cliente">Nome do cliente</label>
        <input
          id="campo-nome_cliente"
          type="text"
          required
          minLength={2}
          maxLength={100}
          autoComplete="off"
          value={valores.nome_cliente}
          onChange={(evento) => alterar("nome_cliente", evento.target.value)}
          aria-describedby="ajuda-nome"
        />
        <small id="ajuda-nome" className="campo__ajuda">
          O nome não é armazenado: a API guarda só as iniciais e um pseudônimo.
        </small>
      </div>

      {SECOES_FORMULARIO.map((secao) => (
        <fieldset key={secao.titulo} className="formulario__secao">
          <legend>{secao.titulo}</legend>
          <div className="formulario__grade">
            {secao.campos.map((nome) => (
              <Campo key={nome} nome={nome} valor={valores[nome]} aoAlterar={alterar} />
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
