/**
 * Cabeçalho no mesmo estilo do banner do meu MVP da sprint de Full Stack: faixa com a foto de
 * fundo, a sprint em versalete, a marca PUC-Rio em branco e o "MVP" em dourado. Monto em HTML,
 * e não como imagem, para o nome da sprint ficar correto e o texto continuar acessível.
 */
import { AUTORIA } from "../constants/autoria";

export function Cabecalho() {
  return (
    <header className="cabecalho">
      <div className="cabecalho__banner">
        <p className="cabecalho__sprint">Sprint: {AUTORIA.sprint}</p>
        <div className="cabecalho__marca" aria-label={`${AUTORIA.instituicao} MVP`}>
          <span className="cabecalho__puc">
            PUC<span className="cabecalho__rio">Rio</span>
          </span>
          <span className="cabecalho__mvp">MVP</span>
        </div>
      </div>
      <div className="cabecalho__sistema">
        <h1>Análise de Risco de Crédito</h1>
        <p>Classificação de bom ou mau pagador com machine learning · dataset German Credit</p>
      </div>
    </header>
  );
}
