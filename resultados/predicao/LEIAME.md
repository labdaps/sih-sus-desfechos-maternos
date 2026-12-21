# Resultados da predição

Resultados agregados do notebook [`notebooks/predicao/05_desempenho_contribuicao.ipynb`](../../notebooks/predicao/05_desempenho_contribuicao.ipynb). Nenhum arquivo desta pasta contém dados por internação.

| Arquivo | Conteúdo |
| --- | --- |
| `tabela2_desempenho.csv` | AUC ponderada com IC95%, vazamento de informação (encerramento menos admissão), AUPRC, O/E, intercepto e inclinação de calibração |
| `tabela4_dentro_do_estabelecimento.csv` | AUC dentro do estabelecimento com IC95% e número de estabelecimentos com pares |
| `shap_importancia_admissao.csv` | média ponderada do valor SHAP absoluto e proporção de cada variável no modelo de admissão |
| `figura_calibracao_admissao.png`, `figura_shap_admissao.png`, `metricas.json` | gravados pelo 05 |

As três tabelas desta versão foram transcritas da execução de referência da equipe (linhas do gradient boosting, níveis 0 e 4, desfecho óbito), no formato que o notebook 05 grava. A execução dos notebooks deste repositório substitui as tabelas e acrescenta as figuras e o `metricas.json`.
