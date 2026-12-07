# Documentação

| Documento | Conteúdo |
|---|---|
| [Documento de arquitetura](architecture/documento-arquitetura.md) | Requisitos (US01, BDD, ML Canvas, PerSpecML), C4, 4+1, tecnologias, API, segurança, qualidade, métricas, operação e riscos |
| [ADRs](architecture/documento-arquitetura.md#7-registro-de-decisões) | ADR-001 a ADR-009, em `architecture/ADR-00N-*.md` |
| [Relatório de métricas](relatorios/relatorio-metricas-modelos.md) | Comparação dos quatro modelos, otimização, custo dos erros e escolha do SVM |
| [PDF do documento de arquitetura](architecture/entrega/) | Versão para entrega, gerada a partir do Markdown |
| [Roteiro do vídeo](roteiro/roteiro-video.md) | Divisão dos 3 minutos do vídeo |

## Estrutura

```
docs/
├─ architecture/
│  ├─ documento-arquitetura.md      documento mestre
│  ├─ ADR-001-*.md … ADR-009-*.md   decisões
│  ├─ imagens/                      diagramas (gerados de scripts/documentacao/diagramas)
│  └─ entrega/                      PDFs versionados (nunca sobrescritos)
├─ relatorios/
│  ├─ relatorio-metricas-modelos.md
│  └─ imagens/                      gráficos da comparação dos modelos
└─ roteiro/roteiro-video.md
```

## Como regenerar

```bash
python scripts/documentacao/gerar_diagramas.py      # HTML -> PNG em architecture/imagens
python scripts/documentacao/gerar_documento_pdf.py  # Markdown -> PDF em architecture/entrega
```

Os dois scripts usam o Chrome ou o Edge em modo headless. Se nenhum estiver no caminho padrão, informo com `--chrome`.
