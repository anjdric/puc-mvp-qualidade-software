/**
 * Tabela lateral com valores do dataset em DM e o equivalente em reais. A cotação vem
 * do banco da API, com data e fonte, e deixo claro que a conversão é só para dar noção de grandeza.
 */
const formatadorDm = new Intl.NumberFormat("pt-BR");
const formatadorReal = new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" });
const formatadorData = new Intl.DateTimeFormat("pt-BR", { timeZone: "UTC" });

export function TabelaConversao({ conversao }) {
  if (!conversao) {
    return null;
  }

  const realPorDm = Number(conversao.real_por_dm);

  return (
    <aside className="cartao conversao" aria-label="Conversão de DM para real">
      <h2>DM em reais</h2>
      <p className="conversao__taxa">
        1 DM ≈ <strong>{formatadorReal.format(realPorDm)}</strong>
      </p>
      <table>
        <thead>
          <tr>
            <th scope="col">Marcos (DM)</th>
            <th scope="col">Reais (R$)</th>
          </tr>
        </thead>
        <tbody>
          {conversao.valores.map(({ marcos, reais }) => (
            <tr key={marcos}>
              <td>{formatadorDm.format(marcos)}</td>
              <td>{formatadorReal.format(Number(reais))}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <p className="conversao__nota">
        Conversão nominal: 1 € = {formatadorDm.format(Number(conversao.dm_por_euro))} DM (taxa fixa
        de 1999) e 1 € = {formatadorReal.format(Number(conversao.euro_em_reais))} em{" "}
        {formatadorData.format(new Date(conversao.data_referencia))} ({conversao.fonte}). Não
        corrige a inflação desde 1994: serve só para ter noção de grandeza. O modelo continua
        recebendo os valores em DM.
      </p>
    </aside>
  );
}
