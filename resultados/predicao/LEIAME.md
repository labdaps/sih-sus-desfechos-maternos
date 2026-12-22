# Resultados da predição

Resultados agregados do notebook [`notebooks/predicao/05_desempenho_contribuicao.ipynb`](../../notebooks/predicao/05_desempenho_contribuicao.ipynb), para os modelos Mulher e estabelecimento e Mulher, estabelecimento e internação. Nenhum arquivo desta pasta contém dados por internação.

| Arquivo | Conteúdo |
| --- | --- |
| `tabela2_desempenho.csv` | AUC ponderada com IC95%, diferença de AUC entre os modelos, AUPRC, O/E, intercepto e inclinação de calibração |
| `tabela4_dentro_do_estabelecimento.csv` | AUC dentro do estabelecimento com IC95% e número de estabelecimentos com pares |
| `shap_importancia.csv` | média ponderada do valor SHAP absoluto e proporção de cada variável, nos dois modelos |
| `figura_calibracao.png`, `figura_shap.png`, `metricas.json` | gravados pelo 05 |

Os arquivos foram gravados pela execução dos notebooks 04 e 05 deste repositório com os dados da execução de referência da equipe (gradient boosting, desfecho óbito; scikit-learn 1.6.1, shap 0.54.1). O número de variáveis já desconta a idade ao quadrado, retirada do 04 porque nenhuma árvore a usava (contribuição SHAP igual a zero). Os identificadores de internação e de estabelecimento do arquivo de preditores são pseudonimizados; o identificador de estabelecimento preserva a ordem do CNES, de modo que os intervalos do bootstrap por estabelecimento são os mesmos da execução com o CNES.
