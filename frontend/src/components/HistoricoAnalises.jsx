/** Tabela com as análises já feitas, da mais recente para a mais antiga. */
import { CAMPOS_SELECAO, ROTULOS_RESULTADO } from "../constants/camposCliente";

const formatadorData = new Intl.DateTimeFormat("pt-BR", { dateStyle: "short", timeStyle: "short" });
const formatadorValor = new Intl.NumberFormat("pt-BR");

export function HistoricoAnalises({ analises, aoRemover }) {
  return (
    <section className="cartao historico">
      <h2>Histórico de análises</h2>

      {analises.length === 0 ? (
        <p>Nenhuma análise registrada ainda.</p>
      ) : (
        <div className="historico__rolagem">
          <table>
            <thead>
              <tr>
                <th scope="col">Data</th>
                <th scope="col">Cliente</th>
                <th scope="col">Finalidade</th>
                <th scope="col">Valor (DM)</th>
                <th scope="col">Risco</th>
                <th scope="col">Confiança</th>
                <th scope="col">
                  <span className="sr-only">Ações</span>
                </th>
              </tr>
            </thead>
            <tbody>
              {analises.map((analise) => (
                <tr key={analise.id}>
                  <td>{formatadorData.format(new Date(analise.criada_em))}</td>
                  <td>{analise.cliente_nome_abreviado}</td>
                  <td>{CAMPOS_SELECAO.finalidade.opcoes[analise.dados_cliente.finalidade]}</td>
                  <td>{formatadorValor.format(analise.dados_cliente.valor_credito)}</td>
                  <td>
                    <span className={`selo selo--${analise.rotulo}`}>
                      {ROTULOS_RESULTADO[analise.rotulo].titulo}
                    </span>
                  </td>
                  <td>{Math.round(analise.probabilidade * 100)}%</td>
                  <td>
                    <button
                      type="button"
                      className="botao botao--texto"
                      onClick={() => aoRemover(analise.id)}
                      aria-label={`Remover análise de ${analise.cliente_nome_abreviado}`}
                    >
                      Remover
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
