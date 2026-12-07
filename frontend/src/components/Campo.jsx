/**
 * Um campo do formulário. Decido aqui, pela configuração, se ele é numérico ou de seleção,
 * para o formulário não precisar repetir o mesmo JSX dezessete vezes.
 */
import { CAMPOS_NUMERICOS, CAMPOS_SELECAO } from "../constants/camposCliente";
import { InfoCampo } from "./InfoCampo";

export function Campo({ nome, valor, erro, aoAlterar }) {
  const id = `campo-${nome}`;
  const classe = erro ? "campo campo--erro" : "campo";

  if (nome in CAMPOS_SELECAO) {
    const { rotulo, info, opcoes } = CAMPOS_SELECAO[nome];
    return (
      <div className="campo">
        <div className="campo__cabecalho">
          <label htmlFor={id}>{rotulo}</label>
          <InfoCampo id={id} texto={info} />
        </div>
        <select id={id} value={valor} onChange={(evento) => aoAlterar(nome, evento.target.value)}>
          {Object.entries(opcoes).map(([valorOpcao, rotuloOpcao]) => (
            <option key={valorOpcao} value={valorOpcao}>
              {rotuloOpcao}
            </option>
          ))}
        </select>
      </div>
    );
  }

  const { rotulo, info, min, max, passo = 1, ajuda } = CAMPOS_NUMERICOS[nome];
  // O leitor de tela lê o erro primeiro e depois a ajuda do campo.
  const descricao = [erro && `${id}-erro`, ajuda && `${id}-ajuda`].filter(Boolean).join(" ");
  return (
    <div className={classe}>
      <div className="campo__cabecalho">
        <label htmlFor={id}>{rotulo}</label>
        <InfoCampo id={id} texto={info} />
      </div>
      <input
        id={id}
        type="number"
        min={min}
        max={max}
        step={passo}
        value={valor}
        onChange={(evento) => aoAlterar(nome, evento.target.valueAsNumber)}
        aria-invalid={Boolean(erro)}
        aria-describedby={descricao || undefined}
      />
      {erro && (
        <small id={`${id}-erro`} className="campo__erro">
          {erro}
        </small>
      )}
      {ajuda && (
        <small id={`${id}-ajuda`} className="campo__ajuda">
          {ajuda}
        </small>
      )}
    </div>
  );
}
