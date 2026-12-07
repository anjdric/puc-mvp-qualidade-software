/** Rodapé fixo com a autoria do trabalho, visível em qualquer ponto da rolagem. */
import { AUTORIA } from "../constants/autoria";

export function Rodape() {
  return (
    <footer className="rodape">
      <span className="rodape__autor">
        <strong>{AUTORIA.autor}</strong> · {AUTORIA.cargo}
      </span>
      <a className="rodape__contato" href={`mailto:${AUTORIA.contato}`}>
        {AUTORIA.contato}
      </a>
      <span>
        {AUTORIA.instituicao} · {AUTORIA.curso} · {AUTORIA.ano}
      </span>
    </footer>
  );
}
