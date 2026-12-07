/** Mostra o resultado da última análise feita. */
import { ROTULOS_RESULTADO } from "../constants/camposCliente";

export function ResultadoAnalise({ analise }) {
  if (!analise) {
    return (
      <section className="cartao resultado resultado--vazio" aria-live="polite">
        <h2>Resultado</h2>
        <p>Preencha o formulário e clique em “Analisar risco”.</p>
      </section>
    );
  }

  const { titulo, descricao } = ROTULOS_RESULTADO[analise.rotulo];
  const confianca = Math.round(analise.probabilidade * 100);

  return (
    <section className={`cartao resultado resultado--${analise.rotulo}`} aria-live="polite">
      <h2>Resultado</h2>
      <p className="resultado__cliente">Cliente {analise.cliente_nome_abreviado}</p>
      <p className="resultado__titulo">{titulo}</p>
      <p>{descricao}</p>
      <div className="resultado__confianca">
        <span>Confiança do modelo: {confianca}%</span>
        <progress max="100" value={confianca} aria-label="Confiança do modelo" />
      </div>
      <p className="resultado__aviso">
        A classificação apoia a decisão do analista, mas não a substitui.
      </p>
    </section>
  );
}
