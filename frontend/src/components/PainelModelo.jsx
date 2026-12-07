/** Mostra qual modelo está respondendo e o desempenho dele no teste. Transparência para o analista. */
const formatarPercentual = (valor) => `${Math.round(valor * 100)}%`;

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
