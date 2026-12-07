# Roteiro do vídeo (até 3 minutos)

O enunciado pede um vídeo de no máximo 3 minutos mostrando a aplicação rodando e chamando o modelo, avaliado por qualidade, completude, objetividade e clareza (2 pontos). O roteiro cobre também o que pesa no resto da nota: o processo de criação do modelo, a análise dos resultados, a integração com a aplicação e o teste automatizado.

## Antes de gravar

- Back-end rodando (`flask run`) e front-end rodando (`npm run dev`).
- Banco limpo: com a API parada, apague `backend/instance/analises.sqlite3` e suba de novo.
- Abas abertas, nesta ordem: README no GitHub, notebook no Colab (já executado, com o sumário lateral aberto para pular entre as seções), ADR-009 no GitHub, front-end e Swagger.
- Terminal na pasta `backend`, com o venv ativo, pronto para `python -m pytest -v`.
- Notificações desligadas e zoom do navegador em 100%.

## Clientes de exemplo

Os campos não citados ficam com o valor que a tela já traz.

- **Ana Souza (alto risco, cerca de 92%):** Negócios, 12000 DM, 48 meses, parcela 4, saldo Negativo, histórico "Teve atrasos no passado", outros parcelamentos "Em banco", Sem patrimônio, 22 anos, emprego "Menos de 1 ano", moradia Aluguel.
- **Carlos Lima (baixo risco, cerca de 97%):** 2500 DM, 12 meses, "Não tem conta", poupança "Acima de 1.000 DM", histórico "Conta crítica", patrimônio Imóvel, 45 anos, emprego "7 anos ou mais".

## Roteiro

### 1. Abertura (0:00 a 0:12)

**Tela:** README no GitHub, no topo, com o banner.

> Olá, eu sou o Paulo Cesar Luna. Este é o meu MVP da sprint de Qualidade de Software, Segurança e Sistemas Inteligentes: um sistema que classifica o risco de crédito de um cliente com machine learning.

### 2. A base desbalanceada e as métricas (0:12 a 0:45)

**Tela:** notebook no Colab, seção **2.6 Gráfico: distribuição das classes (70% bons e 30% maus)**.

> Usei o German Credit, da UCI: mil clientes de um banco alemão, marcados como bom ou mau pagador. O primeiro ponto é que a base é desbalanceada: setenta por cento são bons pagadores e trinta por cento, maus. Um modelo que aprova todo mundo já acerta setenta por cento sem aprender nada, então a acurácia comum não serve para defender o modelo. Eu uso a acurácia balanceada, que dá o mesmo peso às duas classes, e olho o recall de cada uma: quantos maus pagadores o modelo pega e quantos bons ele aprova. Deixar passar um mau pagador é o erro mais caro para o banco.

### 3. Critérios de aceitação como decisão de arquitetura (0:45 a 1:10)

**Tela:** notebook, seções **1.1 História de usuário** e **1.2 Critérios de aceitação (BDD)**. Depois, no GitHub, o arquivo `docs/architecture/ADR-009-teste-de-desempenho.md`.

> Essas métricas viraram uma decisão de arquitetura. Escrevi a história de usuário com critérios de aceitação: pegar pelo menos setenta por cento dos maus pagadores, aprovar pelo menos sessenta e cinco por cento dos bons e ter acurácia balanceada de no mínimo setenta por cento. Esses mesmos números são os limites de um teste automatizado no back-end, que funciona como um portão: modelo que não atinge os critérios não entra na aplicação.

### 4. Treinamento e escolha do modelo (1:10 a 1:50)

**Tela:** notebook, nesta ordem: **4. Separação entre treino e teste (holdout)**, **5. Transformação dos dados**, **6.1 Gráfico: linha de base dos quatro algoritmos**, **7.1 Busca em grade (GridSearchCV)**, **8.1 Métricas de todos os modelos no teste** (a linha do KNN mostra a acurácia de 0,78 com recall de mau pagador baixo), **8.2 Quais modelos atendem os critérios de aceitação (US01)** e **8.3 Modelo escolhido, relatório e matriz de confusão**.

> No treino, separo oitenta por cento dos dados para treino e vinte para teste, estratificado, mantendo o setenta-trinta nos dois. Monto pipelines com padronização ou normalização e comparo KNN, Árvore de Classificação, Naive Bayes e SVM, com validação cruzada de dez partições e grid search nos hiperparâmetros. Repare que o KNN tem a maior acurácia, setenta e oito por cento, mas deixa passar mais da metade dos maus pagadores. O único que atendeu os três critérios foi o SVM: acurácia balanceada de setenta e seis por cento, oitenta por cento dos maus identificados e setenta e um por cento dos bons aprovados.

### 5. Segurança (1:50 a 2:02)

**Tela:** notebook, seção **3. Preparação dos dados e minimização (segurança)**, na tabela de atributos removidos.

> Também tirei do modelo sexo e estado civil, nacionalidade e telefone, que não medem a capacidade de pagar, e a API não grava o nome do cliente, só as iniciais e um pseudônimo.

### 6. Aplicação rodando (2:02 a 2:40)

**Tela:** Front-end em http://localhost:5173. Preencher a Ana Souza e analisar; depois o Carlos Lima; terminar com dois segundos no Swagger.

> Na aplicação, o back-end em Flask carrega o arquivo do modelo exportado pelo notebook e confere o hash antes de usar. No front-end em React, preencho um cliente: vinte e dois anos, saldo negativo, atrasos no passado, doze mil marcos em quarenta e oito meses. O modelo responde alto risco. Outro cliente, com imóvel, poupança e prazo curto, sai como baixo risco. A API está documentada no Swagger.

### 7. O teste automatizado em ação (2:40 a 2:55)

**Tela:** Terminal na pasta backend, rodando `python -m pytest -v`.

> Por fim, o portão funcionando. O PyTest carrega o modelo, roda nos duzentos clientes de teste, que ele nunca viu, e confere os três critérios. Se eu colocar um modelo pior no lugar, o teste falha e ele não chega à aplicação.

### 8. Fechamento (2:55 a 3:00)

**Tela:** README no GitHub.

> O código, o notebook e a documentação estão no repositório. Obrigado.

## Depois de gravar

- Subir o vídeo (YouTube não listado ou Google Drive com acesso por link).
- Colocar o link na linha "Vídeo de até 3 minutos" da tabela de entregáveis do README.
