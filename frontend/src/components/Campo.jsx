/**
 * Um campo do formulário. Decido aqui, pela configuração, se ele é numérico ou de seleção,
 * para o formulário não precisar repetir o mesmo JSX dezessete vezes.
 */
import { CAMPOS_NUMERICOS, CAMPOS_SELECAO } from "../constants/camposCliente";

export function Campo({ nome, valor, aoAlterar }) {
  const id = `campo-${nome}`;

  if (nome in CAMPOS_SELECAO) {
    const { rotulo, opcoes } = CAMPOS_SELECAO[nome];
    return (
      <div className="campo">
        <label htmlFor={id}>{rotulo}</label>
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

  const { rotulo, min, max, passo = 1, ajuda } = CAMPOS_NUMERICOS[nome];
  return (
    <div className="campo">
      <label htmlFor={id}>{rotulo}</label>
      <input
        id={id}
        type="number"
        required
        min={min}
        max={max}
        step={passo}
        value={valor}
        onChange={(evento) => aoAlterar(nome, evento.target.valueAsNumber)}
        aria-describedby={ajuda ? `${id}-ajuda` : undefined}
      />
      {ajuda && (
        <small id={`${id}-ajuda`} className="campo__ajuda">
          {ajuda}
        </small>
      )}
    </div>
  );
}
