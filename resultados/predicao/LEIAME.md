# Resultados da predição

Resultados agregados do notebook [`notebooks/predicao/05_desempenho_contribuicao.ipynb`](../../notebooks/predicao/05_desempenho_contribuicao.ipynb): predição do óbito hospitalar e do near miss materno na internação para o parto, modelados separadamente, com os modelos Mulher e estabelecimento e Mulher, estabelecimento e internação. Cada tabela traz uma coluna `desfecho`. Nenhum arquivo desta pasta contém dados por internação.

| Arquivo | Conteúdo |
| --- | --- |
| `tabela2_desempenho.csv` | por desfecho e modelo: AUC ponderada com IC95%, diferença de AUC entre os modelos, AUPRC, O/E, intercepto e inclinação de calibração |
| `tabela4_dentro_do_estabelecimento.csv` | por desfecho e modelo: AUC dentro do estabelecimento com IC95% e número de estabelecimentos com pares |
| `shap_importancia.csv` | por desfecho e modelo: média ponderada do valor SHAP absoluto e proporção de cada variável |
| `sobreposicao_procedimento.csv` | near miss: eventos e não eventos do teste cujo procedimento realizado está na lista de critérios, por procedimento |
| `cirurgias_multiplas_por_ano.csv` | internações com "tratamento c/ cirurgias múltiplas" como procedimento realizado, por ano, entre eventos e não eventos de near miss da amostra (internações sem óbito) |
| `sem_procedimento_realizado.csv` | AUC global e dentro do estabelecimento do modelo Mulher, estabelecimento e internação do near miss ajustado sem o procedimento realizado (análise complementar; não substitui a Tabela 2) |
| `figura_calibracao.png`, `figura_shap.png` | calibração por décimo de probabilidade e dez maiores contribuições SHAP, uma linha por desfecho e uma coluna por modelo |
| `metricas.json` | resumo das medidas por desfecho |

Os arquivos foram gravados pela execução dos notebooks 04 e 05 deste repositório (extração da PCDaS de 10/12/2026; gradient boosting ajustado com os pesos de amostragem; scikit-learn 1.6.1, shap 0.54.1). Os identificadores de internação e de estabelecimento do arquivo de preditores são pseudonimizados; o identificador de estabelecimento preserva a ordem do CNES.
