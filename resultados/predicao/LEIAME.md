# Resultados da predição

Resultados agregados do notebook [`notebooks/predicao/05_desempenho_contribuicao.ipynb`](../../notebooks/predicao/05_desempenho_contribuicao.ipynb), para os modelos Mulher e estabelecimento e Todos os campos da AIH. Nenhum arquivo desta pasta contém dados por internação.

| Arquivo | Conteúdo |
| --- | --- |
| `tabela2_desempenho.csv` | AUC ponderada com IC95%, diferença de AUC entre os modelos, AUPRC, O/E, intercepto e inclinação de calibração |
| `tabela4_dentro_do_estabelecimento.csv` | AUC dentro do estabelecimento com IC95% e número de estabelecimentos com pares |
| `shap_importancia.csv` | média ponderada do valor SHAP absoluto e proporção de cada variável, nos dois modelos |
| `figura_calibracao.png`, `figura_shap.png`, `metricas.json` | gravados pelo 05 |

As três tabelas desta versão foram transcritas da execução de referência da equipe (gradient boosting, desfecho óbito), no formato que o notebook 05 grava. O número de variáveis já desconta a idade ao quadrado, retirada do 04 porque nenhuma árvore a usava (contribuição SHAP igual a zero). A execução dos notebooks deste repositório substitui as tabelas e acrescenta as figuras e o `metricas.json`.
