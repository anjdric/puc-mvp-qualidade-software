/**
 * Ícone de informação ao lado do rótulo de um campo. Uso um botão (e não um ícone solto)
 * para a explicação abrir também pelo teclado: o texto aparece no hover e no foco,
 * e fica ligado ao botão por aria-describedby para leitores de tela.
 */
export function InfoCampo({ id, texto }) {
  const idTexto = `${id}-info`;
  return (
    <span className="info">
      <button
        type="button"
        className="info__botao"
        aria-label="Mais informações"
        aria-describedby={idTexto}
      >
        i
      </button>
      <span id={idTexto} role="tooltip" className="info__texto">
        {texto}
      </span>
    </span>
  );
}
