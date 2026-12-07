# Roteiro do vídeo (até 3 minutos)

O enunciado pede um vídeo de no máximo 3 minutos mostrando a aplicação rodando e chamando o modelo. São sete blocos. A fala de cada bloco cabe no tempo indicado num ritmo de conversa, sem pressa.

## Antes de gravar

- Back-end rodando (`flask run`) e front-end rodando (`npm run dev`).
- Banco limpo: com a API parada, apague `backend/instance/analises.sqlite3` e suba de novo.
- Abas abertas, nesta ordem: README no GitHub, notebook no Colab (já executado), front-end em http://localhost:5173 e Swagger em http://localhost:5000/openapi/swagger.
- Terminal aberto na pasta `backend`, com o venv ativado, pronto para `python -m pytest -v`.
- Notificações do Windows desligadas e zoom do navegador em 100%.

## Clientes de exemplo

Os dois perfis abaixo foram testados no modelo. Os campos que não aparecem na tabela ficam com o valor que a tela já traz.

| Campo | Ana Souza (alto risco) | Carlos Lima (baixo risco) |
|---|---|---|
| Finalidade | Negócios | (padrão) |
| Valor do crédito (DM) | 12000 | 2500 |
| Prazo (meses) | 48 | 12 |
| Peso da parcela na renda | 4 | (padrão) |
| Saldo em conta corrente | Negativo | Não tem conta |
| Poupança e aplicações | (padrão) | Acima de 1.000 DM |
| Histórico de crédito | Teve atrasos no passado | Conta crítica |
| Outros parcelamentos | Em banco | (padrão) |
| Principal patrimônio | Sem patrimônio | Imóvel |
| Idade | 22 | 45 |
| Tempo no emprego atual | Menos de 1 ano | 7 anos ou mais |
| Moradia | Aluguel | (padrão) |
| **Resultado esperado** | **Alto risco, cerca de 92%** | **Baixo risco, cerca de 97%** |

## Roteiro

### 1. Abertura (0:00 a 0:15)

**Tela:** README no GitHub, no topo, com o banner.

> Olá, eu sou o Paulo Cesar Luna. Este é o meu MVP da sprint de Qualidade de Software, Segurança e Sistemas Inteligentes: um sistema que classifica o risco de crédito de um cliente usando machine learning.

### 2. O problema e os dados (0:15 a 0:35)

**Tela:** notebook no Colab, seção 1 (história de usuário) e depois o gráfico de distribuição das classes.

> O problema é ajudar o analista a decidir se aprova um crédito. Usei o German Credit, da UCI: mil clientes de um banco alemão, cada um marcado como bom ou mau pagador. A base é desbalanceada, setenta por cento de bons, então a acurácia simples engana. Por isso avalio pela acurácia balanceada e pelo recall de cada classe.

### 3. Treinamento e escolha do modelo (0:35 a 1:15)

**Tela:** rolar o notebook pelas seções 4 a 8. Parar no gráfico de critérios de aceitação e depois na matriz de confusão do SVM.

> No notebook, carrego os dados por URL, separo oitenta por cento para treino e vinte para teste, de forma estratificada, e monto pipelines com padronização ou normalização. Comparo KNN, Árvore de Classificação, Naive Bayes e SVM com validação cruzada de dez partições e otimizo os hiperparâmetros com grid search.
>
> Antes de treinar, defini critérios de aceitação: pegar pelo menos setenta por cento dos maus pagadores, aprovar pelo menos sessenta e cinco por cento dos bons e ter acurácia balanceada de no mínimo setenta por cento. Só o SVM atendeu os três. No teste, ele identificou oitenta por cento dos maus pagadores e aprovou setenta e um por cento dos bons. Exporto o modelo com joblib, junto com um arquivo de metadados com as métricas e o hash do arquivo.

### 4. Segurança (1:15 a 1:35)

**Tela:** tabela de atributos removidos na seção 3 do notebook.

> Tirei três atributos do modelo. Sexo e estado civil, porque são condições pessoais e não medem a capacidade de pagar. Nacionalidade, porque indica origem e não comportamento financeiro. E telefone, porque não tem relação com o risco. Na aplicação, o nome do cliente nunca é gravado: a API guarda só as iniciais e um pseudônimo.

### 5. Aplicação rodando (1:35 a 2:25)

**Tela:** front-end em http://localhost:5173.

> Esta é a aplicação. O front-end é React e o back-end é uma API Flask com o modelo embarcado. Cada campo tem um ícone de ajuda explicando o que significa. Como o dataset é alemão, os valores estão em marcos, e a tabela do lado dá uma noção em reais.

**Ação:** preencher a Ana Souza e clicar em **Analisar risco**.

> A Ana tem vinte e dois anos, saldo negativo, já atrasou pagamentos e quer doze mil marcos em quarenta e oito meses. O modelo classifica como alto risco.

**Ação:** preencher o Carlos Lima e analisar. Descer até o histórico.

> Já o Carlos, com quarenta e cinco anos, imóvel e poupança, sai como baixo risco. As duas análises ficam no histórico, gravadas no SQLite só com as iniciais.

**Tela:** Swagger, por dois ou três segundos.

> A API é documentada no Swagger, com as rotas, os exemplos e os erros de cada uma.

### 6. Teste automatizado do modelo (2:25 a 2:50)

**Tela:** terminal, rodar `python -m pytest -v`.

> Por fim, o teste com PyTest. Ele carrega o modelo exportado, roda nos dados de teste e confere os mesmos três critérios. Se alguém treinar um modelo pior e colocar no lugar, o teste falha e esse modelo não vai para a aplicação.

### 7. Fechamento (2:50 a 3:00)

**Tela:** README no GitHub.

> O código, o notebook e a documentação, com as decisões de arquitetura, estão neste repositório. Obrigado.

## Depois de gravar

- Subir o vídeo (YouTube não listado ou Google Drive com acesso por link).
- Colocar o link na linha "Vídeo de até 3 minutos" da tabela de entregáveis do README.
