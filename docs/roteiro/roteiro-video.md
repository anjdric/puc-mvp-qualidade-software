# Roteiro do vídeo (até 3 minutos)

O enunciado pede um vídeo de no máximo 3 minutos mostrando a aplicação rodando e chamando o modelo, avaliado por qualidade, completude, objetividade e clareza (2 pontos). O roteiro cobre também o que pesa no resto da nota: o processo de criação do modelo, a análise dos resultados, a integração com a aplicação e o teste automatizado.

## Antes de gravar

- Back-end rodando (`flask run`) e front-end rodando (`npm run dev`).
- Banco limpo: com a API parada, apague `backend/instance/analises.sqlite3` e suba de novo.
- Abas abertas, nesta ordem: README no GitHub, notebook no Colab (já executado, com o sumário lateral aberto para pular entre as seções), ADR-009 e ADR-005 no GitHub, pasta `backend/credito_api/ml/artefatos` aberta no VS Code, front-end e Swagger.
- Terminal na pasta `backend`, com o venv ativo, pronto para `python -m pytest -v`.
- Notificações desligadas e zoom do navegador em 100%.

## Clientes de exemplo

No vídeo, uso os botões de **Gerar perfil**. Se preferir preencher à mão, use estes clientes; os campos não citados ficam com o valor que a tela já traz.

- **Ana Souza (alto risco, cerca de 92%):** Negócios, 12000 DM, 48 meses, parcela 4, saldo Negativo, histórico "Teve atrasos no passado", outros parcelamentos "Em banco", Sem patrimônio, 22 anos, emprego "Menos de 1 ano", moradia Aluguel.
- **Carlos Lima (baixo risco, cerca de 97%):** 2500 DM, 12 meses, "Não tem conta", poupança "Acima de 1.000 DM", histórico "Conta crítica", patrimônio Imóvel, 45 anos, emprego "7 anos ou mais".

## Roteiro

### 1. Abertura (0:00 a 0:10)

**Tela:** README no GitHub, no topo, com o banner.

> Olá, eu sou o Paulo Cesar Luna. Este é o meu MVP da sprint de Qualidade de Software, Segurança e Sistemas Inteligentes: um sistema que classifica o risco de crédito de um cliente com machine learning.

### 2. A base desbalanceada e as métricas (0:10 a 0:38)

**Tela:** notebook no Colab, seção **2.6 Gráfico: distribuição das classes (70% bons e 30% maus)**.

> Usei o German Credit, da UCI: mil clientes de um banco alemão, marcados como bom ou mau pagador. A base é desbalanceada: setenta por cento são bons pagadores e trinta, maus. Um modelo que aprova todo mundo já acerta setenta por cento sem aprender nada, então a acurácia comum não serve para defender o modelo. Por isso uso a acurácia balanceada, que dá o mesmo peso às duas classes, e o recall de cada uma: quantos maus pagadores o modelo pega e quantos bons ele aprova.

### 3. Critérios de aceitação como decisão de arquitetura (0:38 a 0:58)

**Tela:** notebook, seções **1.1 História de usuário** e **1.2 Critérios de aceitação (BDD)**. Depois, no GitHub, `docs/architecture/ADR-009-teste-de-desempenho.md`.

> Essas métricas viraram os critérios de aceitação da história de usuário: pegar pelo menos setenta por cento dos maus pagadores, aprovar pelo menos sessenta e cinco por cento dos bons e ter acurácia balanceada mínima de setenta por cento. E essa foi uma decisão de arquitetura: os mesmos números são o limite de um teste automatizado no back-end, que eu mostro no final.

### 4. Treinamento e escolha do modelo (0:58 a 1:32)

**Tela:** notebook, nesta ordem: **4 - Separação entre treino e teste (holdout)**, **5 - Transformação dos dados**, **6.1 Gráfico: linha de base dos quatro algoritmos**, **7.1 Busca em grade (GridSearchCV)**, **8.1 Métricas de todos os modelos no teste** (na linha do KNN, a acurácia de 0,78 com recall de mau pagador baixo), **8.2 Quais modelos atendem os critérios de aceitação (US01)** e **8.3 Modelo escolhido, relatório e matriz de confusão**.

> No treino, separo oitenta por cento para treino e vinte para teste, estratificado, mantendo o setenta-trinta nos dois. Monto pipelines com padronização ou normalização e comparo KNN, Árvore, Naive Bayes e SVM, com validação cruzada de dez partições e grid search. Repare que o KNN tem a maior acurácia, setenta e oito por cento, mas deixa passar mais da metade dos maus pagadores. Só o SVM atendeu os três critérios: acurácia balanceada de setenta e seis por cento, oitenta por cento dos maus identificados e setenta e um por cento dos bons aprovados.

### 5. Segurança (1:32 a 1:42)

**Tela:** notebook, seção **3 - Preparação dos dados e minimização (segurança)**, na tabela de atributos removidos.

> Também tirei do modelo sexo e estado civil, nacionalidade e telefone, que não medem a capacidade de pagar, e a API não grava o nome completo do cliente, só o primeiro nome com as iniciais do resto e um pseudônimo.

### 6. Aplicação rodando (1:42 a 2:12)

**Tela:** front-end em http://localhost:5173. Em **Gerar perfil**, clicar em **Mau pagador** e depois em **Analisar risco**; fechar a janela do resultado. Repetir com **Bom pagador**. Terminar com dois segundos no Swagger, em http://localhost:5000/openapi/swagger.

> Agora a aplicação. Para agilizar o teste, criei cenários de preenchimento automático com clientes reais da base de teste: bom, mau ou misto. Escolho um mau pagador e analiso: a API em Flask passa os dados para o modelo, e o resultado aparece numa janela, alto risco. Com um bom pagador, sai baixo risco.

### 7. Como um modelo novo entra na aplicação (2:12 a 2:55)

**Tela:** no GitHub, `docs/architecture/ADR-005-modelo-embarcado.md`; depois a pasta `backend/credito_api/ml/artefatos` (VS Code ou GitHub); por fim o selo verde do CI no README do GitHub e o selo **Validado** no painel **Modelo em uso**.

> E como um modelo novo entra na aplicação? Não existe tela de upload, e isso é de propósito: o arquivo joblib pode executar código quando é carregado, então aceitar um modelo enviado pela tela abriria uma porta no servidor. O modelo só entra copiado para a pasta do back-end, pelo repositório, e a API confere o hash do arquivo antes de carregar. E tem trava automática: a API se recusa a usar um modelo que não passa nos critérios, testando nos duzentos clientes que ele nunca viu, e o CI roda o PyTest a cada push. Passou, o modelo entra. Falhou, fica de fora.

### 8. Fechamento (2:55 a 3:00)

**Tela:** README no GitHub.

> O código, o notebook e a documentação estão no repositório. Obrigado.

## Depois de gravar

- Subir o vídeo (YouTube não listado ou Google Drive com acesso por link).
- Colocar o link na linha "Vídeo de até 3 minutos" da tabela de entregáveis do README.
