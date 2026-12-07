/**
 * Faixa "Gerar perfil": preenche o formulário com um cliente de exemplo,
 * para quem está conhecendo a aplicação só conferir e clicar em "Analisar risco".
 * Os perfis são clientes reais do conjunto de teste (veja constants/perfisExemplo.js).
 */
import { gerarPerfil } from "../constants/perfisExemplo";

const OPCOES = [
  {
    tendencia: "bom_pagador",
    rotulo: "Bom pagador",
    descricao: "Cliente real que pagou bem",
    classe: "gerador__botao--baixo",
  },
  {
    tendencia: "mau_pagador",
    rotulo: "Mau pagador",
    descricao: "Cliente real que pagou mal",
    classe: "gerador__botao--alto",
  },
  {
    tendencia: "misto",
    rotulo: "Misto",
    descricao: "50% de chance para cada lado: descubra o resultado",
    classe: "gerador__botao--aleatorio",
  },
];

export function GeradorPerfil({ aoGerar }) {
  function gerar(tendencia) {
    aoGerar(gerarPerfil(tendencia));
    // Levo o analista até o formulário já preenchido.
    document.getElementById("nova-analise")?.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  return (
    <section className="cartao gerador" aria-labelledby="gerador-titulo">
      <div className="gerador__texto">
        <h2 id="gerador-titulo">
          Gerar perfil{" "}
          <span className="gerador__selo">(preenchimento por automação – simulação)</span>
        </h2>
        <p>
          Escolha a tendência e o formulário é preenchido com um cliente real do conjunto de teste,
          que o modelo nunca viu no treino. O nome é inventado. Depois, é só conferir e clicar em
          “Analisar risco”.
        </p>
      </div>
      <div className="gerador__botoes">
        {OPCOES.map(({ tendencia, rotulo, descricao, classe }) => (
          <button
            key={tendencia}
            type="button"
            className={`botao gerador__botao ${classe}`}
            onClick={() => gerar(tendencia)}
          >
            <span className="gerador__rotulo">{rotulo}</span>
            <span className="gerador__descricao">{descricao}</span>
          </button>
        ))}
      </div>
    </section>
  );
}
