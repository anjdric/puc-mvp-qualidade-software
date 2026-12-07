# Roteiro do vídeo (até 3 minutos)

O enunciado pede um vídeo de no máximo 3 minutos mostrando a aplicação rodando e chamando o modelo. Divido o tempo assim:

| Tempo | Tela | O que eu falo |
|---|---|---|
| 0:00 a 0:20 | README no GitHub | "Este é o meu MVP de análise de risco de crédito. Treinei um modelo de classificação no dataset German Credit e o embarquei numa aplicação Flask com front-end React." |
| 0:20 a 0:55 | Notebook no Colab, rolando pelas seções | "No notebook, removo sexo, estado civil, nacionalidade e telefone, que não medem a capacidade de pagar, separo treino e teste, comparo KNN, árvore, Naive Bayes e SVM com validação cruzada e otimização de hiperparâmetros. O SVM venceu, com acurácia balanceada de 0,76 e 80% de acerto nos maus pagadores, e é exportado com os metadados." |
| 0:55 a 1:15 | Terminal: `python -m pytest` | "Este é o teste automatizado: ele verifica os critérios de aceitação da história de usuário. Se alguém trocar o modelo por um pior, os testes falham." |
| 1:15 a 1:30 | Swagger em `localhost:5000/openapi` | "A API é documentada com OpenAPI, versionada em `/api/v1` e valida cada campo." |
| 1:30 a 2:30 | Front-end em `localhost:5173` | Faço duas análises: um cliente de alto risco (saldo negativo, atrasos passados, 12.000 DM em 48 meses, 22 anos) e um de baixo risco (sem conta, conta crítica, poupança acima de 1.000 DM, 2.500 DM em 12 meses, 45 anos). Mostro o resultado, a confiança, o painel do modelo e o histórico. Removo uma análise. |
| 2:30 a 2:55 | Histórico e seção 10 do documento de arquitetura | "O nome do cliente não é armazenado: a API guarda só as iniciais e um pseudônimo HMAC. Atributos como sexo e nacionalidade ficaram fora do modelo." |
| 2:55 a 3:00 | README | "Código, notebook e documentação estão no repositório. Obrigado." |

## Antes de gravar

- Subir o back-end e o front-end e apagar o histórico de testes anteriores.
- Deixar o notebook já executado no Colab.
- Fechar abas e notificações.
