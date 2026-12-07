/** Mostra qual modelo está respondendo e o desempenho dele no teste. Transparência para o analista. */
const formatarPercentual = (valor) => `${Math.round(valor * 100)}%`;

// A API valida o modelo contra os critérios da US01 toda vez que sobe. Mostro o resultado:
// um modelo reprovado fica bloqueado e as análises são recusadas.
function SeloValidacao({ validacao }) {
  if (validacao.aprovado) {
    return (
      <p className="painel-modelo__selo painel-modelo__selo--ok">
        ✓ Validado na subida da API: atende os critérios da US01
      </p>
    );
  }
  return (
    <p className="painel-modelo__selo painel-modelo__selo--bloqueado" role="alert">
      Modelo bloqueado: {validacao.falhas.join("; ")}
    </p>
  );
}

export function PainelModelo({ modelo }) {
  if (!modelo) {
    return null;
  }

  const { metricas_teste: metricas } = modelo;

  return (
    <aside className="cartao painel-modelo" aria-label="Modelo em uso">
      <h2>Modelo em uso</h2>
      <p>
        <strong>{modelo.algoritmo}</strong> versão {modelo.versao}
      </p>
      {modelo.validacao && <SeloValidacao validacao={modelo.validacao} />}
      <dl>
        <div>
          <dt>Acurácia balanceada</dt>
          <dd>{formatarPercentual(metricas.acuracia_balanceada)}</dd>
        </div>
        <div>
          <dt>Acerto em maus pagadores</dt>
          <dd>{formatarPercentual(metricas.recall_mau_pagador)}</dd>
        </div>
        <div>
          <dt>Acerto em bons pagadores</dt>
          <dd>{formatarPercentual(metricas.recall_bom_pagador)}</dd>
        </div>
      </dl>
    </aside>
  );
}
