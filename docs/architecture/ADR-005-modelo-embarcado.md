# ADR-005: Modelo embarcado no back-end como pipeline joblib

**Data:** 06/12/2026 · **Status:** ✅ Aceita · **Tipo:** Integração

## 1. Contexto

O enunciado pede que o modelo seja servido de forma embarcada no back-end. Também preciso garantir que o pré-processamento feito em produção seja idêntico ao do treino.

## 2. Decisão

### D1. Modelo embarcado no back-end como pipeline joblib

- O notebook exporta o **pipeline completo** do scikit-learn (escala, one-hot e classificador) com `joblib`. O back-end envia os dados brutos e não repete nenhuma transformação.
- Junto com o modelo, o notebook exporta um arquivo de **metadados** (versão, algoritmo, métricas, features, categorias, versão do scikit-learn e **hash SHA-256** do arquivo).
- O back-end carrega o modelo **uma vez**, na subida, dentro do adaptador `ClassificadorCredito`, que é a única classe que conhece scikit-learn.
- Antes de carregar, o adaptador confere o hash. Se não bater, a API não sobe.
- O `requirements.txt` fixa a mesma versão do scikit-learn usada no treino, e um teste confere isso.

## 3. Alternativas descartadas

| Alternativa | Por que descartei |
|---|---|
| Serviço de modelo separado (outra API) | o enunciado pede o modelo embarcado e seria infraestrutura demais para um MVP |
| Exportar só o classificador e repetir o pré-processamento na API | duplica lógica e abre espaço para divergência entre treino e produção |
| ONNX | exige conversão extra; fica como evolução, já que só o adaptador mudaria |

## 4. Consequências

- Treino e produção usam exatamente as mesmas transformações.
- O `joblib` executa código ao desserializar. Por isso só carrego o arquivo do próprio repositório e confiro o hash. O hash protege contra arquivo trocado ou corrompido, mas não contra quem consegue alterar modelo e metadados juntos; para isso, num ambiente real, eu assinaria o artefato.
- Trocar o formato do modelo (por exemplo, ONNX) muda só o adaptador.
- Se o modelo for reexportado no Colab com outra versão do scikit-learn, é preciso atualizar o `requirements.txt`. O teste de contrato avisa.

## Fontes

- scikit-learn: *Model persistence*. https://scikit-learn.org/stable/model_persistence.html
