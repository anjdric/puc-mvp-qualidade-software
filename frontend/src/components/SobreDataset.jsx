/** Área que explica, para quem abre a tela, de onde vêm os dados e o que o modelo faz. */
const FATOS = [
  { valor: "1.000", rotulo: "clientes de um banco alemão" },
  { valor: "1994", rotulo: "ano de publicação do dataset" },
  { valor: "17", rotulo: "atributos usados pelo modelo" },
  { valor: "70 / 30", rotulo: "% de bons e maus pagadores" },
];

// Explico cada atributo removido com o seu motivo, em vez de uma frase genérica.
const REMOVIDOS = [
  {
    atributo: "Sexo e estado civil",
    motivo:
      "condições pessoais que não medem a capacidade de pagar. Mantê-las permitiria tratar de forma diferente clientes com o mesmo histórico financeiro (LGPD, art. 6º, IX).",
  },
  {
    atributo: "Nacionalidade",
    motivo: "indica a origem do cliente, não o seu comportamento financeiro (LGPD, art. 6º, IX).",
  },
  {
    atributo: "Telefone",
    motivo:
      "só indica se há telefone registrado no nome do cliente; não tem relação com o risco e seria um dado guardado sem necessidade (LGPD, art. 6º, III).",
  },
];

export function SobreDataset() {
  return (
    <section className="cartao sobre" aria-labelledby="titulo-sobre">
      <h2 id="titulo-sobre">Sobre os dados</h2>
      <div className="sobre__corpo">
        <div className="sobre__texto">
          <p>
            O modelo foi treinado no <strong>Statlog German Credit Data</strong>, publicado pelo
            professor Hans Hofmann (Universidade de Hamburgo) e mantido pelo UCI Machine Learning
            Repository. Cada linha é um cliente que pediu crédito a um banco alemão, com dados do
            empréstimo, da situação financeira e do perfil, e a indicação se ele pagou bem ou mal.
          </p>
          <p>
            Por ser alemão e anterior ao euro, os valores estão em{" "}
            <strong>marcos alemães (DM)</strong>. O modelo aprende com esses números, por isso o
            formulário também pede os valores em DM; a tabela ao lado ajuda a ter noção de quanto
            eles valem em reais.
          </p>
          <p>
            A partir desses dados, o sistema prevê se um novo cliente tende a ser{" "}
            <strong>bom ou mau pagador</strong>. Três atributos do dataset ficaram fora do modelo:
          </p>
          <ul className="sobre__removidos">
            {REMOVIDOS.map(({ atributo, motivo }) => (
              <li key={atributo}>
                <strong>{atributo}:</strong> {motivo}
              </li>
            ))}
          </ul>
        </div>
        <dl className="sobre__fatos">
          {FATOS.map(({ valor, rotulo }) => (
            <div key={rotulo}>
              <dt>{rotulo}</dt>
              <dd>{valor}</dd>
            </div>
          ))}
        </dl>
      </div>
    </section>
  );
}
