# sih-sus-desfechos-maternos

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25398397.svg)](https://doi.org/10.5281/zenodo.25398397)

Adequação do Sistema de Informações Hospitalares do Sistema Único de Saúde à análise e à predição de desfechos maternos: avaliação da qualidade dos dados nas internações para o parto, Brasil, 2015-2025.

Este repositório contém o código das análises do artigo de mesmo tema. O estudo avalia, campo a campo e ano a ano, o preenchimento da Autorização de Internação Hospitalar (AIH) nas internações para o parto, a estabilidade dos desfechos maternos registrados no sistema (óbito hospitalar e near miss materno) e o efeito de mudanças normativas sobre os registros. O objetivo é identificar o que o SIH-SUS já permite analisar sobre a saúde materna e o que precisaria ser preenchido ou incluído para que o sistema sustente análises individuais, no contexto da transformação digital do SUS.

## Principais resultados

Os números são os desta versão (extração da PCDaS de 10/12/2026) e saem dos notebooks e arquivos indicados.

- **Coorte.** 20.420.860 internações para o parto de mulheres de 10 a 49 anos, de 2015 a 2025 (`campos_01`, `predicao/03`).
- **Campos da AIH.** Dos 114 campos do arquivo reduzido, 44 foram informativos, 30 estavam desativados, 23 eram condicionais, 12 eram pouco informativos e 5 não existiam no período (`campos_01`; [`resultados/classificacao_campos_2025.csv`](resultados/classificacao_campos_2025.csv)).
- **Óbito hospitalar.** 6.214 óbitos, com frequência anual de 26,6 a 39,2 por 100 mil internações para o parto e o maior valor em 2021 (`predicao/03`).
- **Near miss materno.** 59.359 internações com near miss em mulheres que sobreviveram; a frequência passou de 176,4 por 100 mil internações em 2015 para 428,9 em 2025 (`predicao/03`).
- **Predição do óbito.** Com as variáveis da mulher e do estabelecimento, AUC de 0,654 (IC95% 0,642; 0,666) e de 0,576 dentro do estabelecimento; com o acréscimo das variáveis da internação, 0,781 (IC95% 0,767; 0,793) (`predicao/05`; [`resultados/predicao/tabela2_desempenho.csv`](resultados/predicao/tabela2_desempenho.csv)).
- **Predição do near miss.** Com as variáveis da mulher e do estabelecimento, AUC de 0,777 (IC95% 0,774; 0,780) e de 0,555 dentro do estabelecimento; com o acréscimo das variáveis da internação, 0,903 (IC95% 0,901; 0,906). Em 29,9% dos near miss do período de avaliação, o procedimento realizado era um dos critérios que definem o desfecho (`predicao/05`).

A discussão e as limitações de cada resultado estão no notebook correspondente.

## Dados

| Item | Descrição |
| --- | --- |
| Fonte | SIH-SUS, AIH reduzida (arquivos RD), DATASUS |
| Acesso | Plataforma de Ciência de Dados aplicada à Saúde ([PCDaS/ICICT/Fiocruz](https://pcdas.icict.fiocruz.br/)), índice `datasus-sih` |
| Período | internações com data de internação de 1º de janeiro de 2015 a 31 de dezembro de 2025 |
| População | internações para o parto de mulheres de 10 a 49 anos (20.420.860 internações) |
| Campos avaliados | os 114 campos do layout RD; as variáveis derivadas pela PCDaS são usadas apenas para selecionar a população |
| Fonte complementar | Sistema de Informações sobre Mortalidade (SIM), índice `datasus-sim` da PCDaS, para a comparação dos óbitos maternos |
| Serviços profissionais (SP) | arquivos SP do SIH-SUS, que registram cada ato faturado na internação; não estão na PCDaS e foram obtidos do espelho em Parquet do projeto [healthbr-data](https://github.com/SidneyBissoli/healthbr-data) (Bissoli, 2026), com partições por competência e UF iguais às dos arquivos do DATASUS; usados apenas na identificação do near miss |
| Tabela de procedimentos | Tabela de Procedimentos, Medicamentos e OPM do SUS (SIGTAP), uma versão por ano, do FTP do DATASUS; usada para classificar os atos do SP |

A unidade de análise é a internação para o parto. Cada parto corresponde a uma internação, de modo que não há reinternações do mesmo episódio; a exceção é a transferência, em que um mesmo parto pode gerar duas AIH.

Os microdados não são redistribuídos. O repositório contém apenas código e resultados agregados. O acesso à PCDaS requer cadastro na plataforma.

## Estrutura

| Caminho | Conteúdo | Resultados no artigo |
| --- | --- | --- |
| [`notebooks/campos_01_completude.ipynb`](notebooks/campos_01_completude.ipynb) | Preenchimento dos 114 campos por ano, classificação dos campos (inexistente, desativado, condicional, pouco informativo, informativo) e mudanças no período | Tabela 1 e material suplementar |
| [`notebooks/campos_02_analises_complementares.ipynb`](notebooks/campos_02_analises_complementares.ipynb) | Campos sobre a mulher e laqueadura tubária; diagnóstico secundário e near miss por estabelecimento; óbito materno no SIH-SUS e no SIM por unidade da federação; raça/cor antes e depois da eliminação do código "sem informação" | Seções de resultados e discussão |
| [`notebooks/near_miss/01_extracao_rd_sp_healthbr.ipynb`](notebooks/near_miss/01_extracao_rd_sp_healthbr.ipynb) | Extração dos arquivos RD e SP do SIH-SUS do healthbr-data, por competência e UF, e da tabela SIGTAP de cada ano | Etapa anterior à Figura 1A |
| [`notebooks/near_miss/02_desfecho_rotulos_por_aih.ipynb`](notebooks/near_miss/02_desfecho_rotulos_por_aih.ipynb) | Rótulos de near miss materno e de condição potencialmente ameaçadora da vida (PLTC) por AIH, com a via de cada critério | Etapa anterior à Figura 1A |
| [`notebooks/predicao/03_coorte_amostra.ipynb`](notebooks/predicao/03_coorte_amostra.ipynb) | Coorte retrospectiva das internações para o parto, rótulos do near miss por AIH, amostra ponderada (todas as internações com near miss ou óbito e um sorteio de 5,8% das demais) e histórico anual dos estabelecimentos | Métodos (predição) |
| [`notebooks/predicao/04_preditores_modelo.ipynb`](notebooks/predicao/04_preditores_modelo.ipynb) | Variáveis derivadas, conjuntos de variáveis (Mulher e estabelecimento; Mulher, estabelecimento e internação), exclusões justificadas, ajuste do gradient boosting e predição nos anos de teste | Métodos (predição) |
| [`notebooks/predicao/05_desempenho_contribuicao.ipynb`](notebooks/predicao/05_desempenho_contribuicao.ipynb) | Para cada desfecho (óbito e near miss): AUC com IC95%, diferença de AUC, calibração, AUC dentro do estabelecimento e valores SHAP dos dois modelos; no near miss, sobreposição entre o procedimento realizado e a definição do desfecho | Tabelas e figuras de predição |
| [`criterios/codigos_morbidade_materna_revisado_nakamura.csv`](criterios/codigos_morbidade_materna_revisado_nakamura.csv) | Planilha de critérios (CID e procedimentos), a partir de Nakamura-Pereira et al. (2013) e Correa et al. (2023) | |
| [`resultados/`](resultados/) | Tabelas produzidas pelos notebooks (CSV), com dados agregados; os da predição ficam em [`resultados/predicao/`](resultados/predicao/) | |
| [`scripts/executar_notebook.py`](scripts/executar_notebook.py) | Executa um notebook fora do Colab e grava as saídas no próprio arquivo | |

### Definição do near miss

A análise de near miss de `campos_02` usa os rótulos por AIH da definição composta `def_nm_sem_dxprinc_sem_uti`: near miss por diagnóstico secundário ou por procedimento, sem a via do diagnóstico principal e sem as diárias de UTI. Os rótulos são produzidos pelos dois notebooks de [`notebooks/near_miss/`](notebooks/near_miss/), que devem ser executados antes:

1. `01_extracao_rd_sp_healthbr` baixa do healthbr-data os arquivos RD e SP das 27 UF, de 2015 a 2025, e a tabela SIGTAP. Requer as credenciais de acesso ao healthbr-data nos segredos do Colab (`HEALTHBR_KEY_ID` e `HEALTHBR_SECRET`).
2. `02_desfecho_rotulos_por_aih` aplica a planilha de [`criterios/`](criterios/) aos diagnósticos do RD e aos procedimentos do SP e grava uma linha por AIH em `por_aih/`. A planilha deve ser copiada para a pasta `criterios/` da saída do notebook 01 no Google Drive. A versão usada no artigo tem SHA-256 começando por `f0b9861ddc64`, valor que o notebook grava em `config_rotulos.json`. O resultado são 25.993.928 AIH obstétricas com registro no SP e 401.785 AIH com near miss.

Os rótulos cobrem o Brasil inteiro (as 27 unidades da federação, de 2015 a 2025). `campos_02` não refaz a definição: lê os rótulos da pasta `por_aih/` no Google Drive ou, fora do Colab, de `dados/rotulos_sp.parquet`. Os rótulos e os microdados não estão no repositório. Os mesmos rótulos são lidos pelo notebook `predicao/03`.

### Predição

A predição avalia se o SIH-SUS sustenta modelos de probabilidade de óbito hospitalar e de near miss materno na internação para o parto, e quanto do desempenho de um modelo depende de campos da AIH que podem ser consequência da própria gravidade.

- **Desenho.** Coorte retrospectiva das internações para o parto de mulheres de 10 a 49 anos, de 2015 a 2025 (a mesma população dos demais notebooks). Como os desfechos são raros e a coorte tem cerca de 20 milhões de internações, os modelos são ajustados numa amostra ponderada: todas as internações com near miss ou óbito e um sorteio de 5,8% (fração única de 5,802%) das demais, com pesos (1 para as internações com near miss ou óbito e o inverso da fração para as sorteadas) que levam as estimativas à escala da coorte.
- **Desfechos.** Dois, modelados separadamente, com as mesmas variáveis e o mesmo algoritmo: **óbito hospitalar**, em todas as internações, e **near miss materno** (definição `def_nm_sem_dxprinc_sem_uti`, Correa et al., 2023) em mulher que sobreviveu, nas internações sem óbito. Os desfechos não são combinados porque têm fonte e qualidade de registro diferentes: o óbito vem do motivo de saída da AIH; o near miss depende do registro de diagnósticos secundários e de procedimentos, inclusive o procedimento realizado da AIH, que é preditor no segundo modelo. O notebook `predicao/05` quantifica essa sobreposição e relata o segundo modelo do near miss sem o procedimento realizado.
- **Conjuntos de variáveis.** Dois modelos, que diferem apenas nos preditores:
  - **Mulher e estabelecimento** (`mulher_estabelecimento`): idade, local de residência, distância até o hospital, características do estabelecimento no ano anterior, dia da semana e mês;
  - **Mulher, estabelecimento e internação** (`mulher_estabelecimento_internacao`): os anteriores, mais caráter da internação, leito, procedimento solicitado, diagnóstico principal, procedimento realizado, UTI e dias de permanência.

  Os conjuntos são definidos pelo conteúdo dos campos; a razão da escolha está no notebook `predicao/04`. O segundo conjunto inclui campos, como UTI e permanência, que podem ser consequência da gravidade; uma AUC maior nesse conjunto não indica que o modelo sirva para predizer, e ele não é um modelo para uso.
- **Validação temporal.** Ajuste de 2015 a 2022, avaliação de 2023 a 2025.
- **Algoritmo.** Gradient boosting por histograma (`HistGradientBoostingClassifier`), com hiperparâmetros fixos e declarados, ajustado com os pesos de amostragem.
- **Medidas.** AUC ponderada com IC95% por *bootstrap* estratificado pelos estratos de amostragem (300 reamostragens), diferença de AUC entre os modelos, calibração (O/E, intercepto de calibração geral e inclinação), AUC dentro do estabelecimento com *bootstrap* de estabelecimentos (1.000 reamostragens) e valores SHAP dos dois modelos.
- **Variáveis excluídas.** Raça/cor não entra no modelo, por três problemas do registro: a série não é comparável entre o treino e o teste, porque o campo deixou de admitir "sem informação" em 2023; e, segundo revisão integrativa (Soares et al., 2026, [CSHS 2026](https://proceedings.science/proceedings/cshs-2026/paper/237600)), a ausência de informação nos sistemas assistenciais, como o SIH-SUS, é maior que nos de estatísticas vitais e não é aleatória, e a raça/cor registrada pode não corresponder à autodeclaração, com pessoas pretas e pardas registradas como brancas. A exclusão não torna o modelo neutro: variáveis como a UF e as características do estabelecimento podem transmitir ao modelo parte de desigualdades por raça/cor, e, sem o dado, não há grupos de comparação para testar o viés das predições (Fiske et al., *Lancet Digit Health* 2025; 7: e286–94). A equidade das predições por raça/cor não pôde ser avaliada. Também ficam fora os códigos de estabelecimento e de município, o ano e os rótulos de near miss, que são desfecho. A permanência é medida pelos dias de permanência (`DIAS_PERM`), e não pelas diárias cobradas, que o SIH-SUS acresce de um dia quando a saída é por óbito; as diárias de acompanhante (`DIAR_ACOM`) contam diárias cobradas, não a presença do acompanhante garantida pela Lei nº 11.108/2005 (Portaria GM/MS nº 2.418/2005, hoje art. 92 da Portaria de Consolidação GM/MS nº 3/2017), e não foram usadas.
- **Limitações.** Não houve busca de hiperparâmetros, comparação com outros algoritmos, cálculo de benefício líquido nem recalibração; a única análise de sensibilidade é a do modelo de near miss sem o procedimento realizado. As limitações de cada etapa estão descritas ao fim dos notebooks.
- **Pandemia de covid-19.** O período de ajuste inclui 2020 e 2021, que concentraram 29,1% dos óbitos (1.357 de 4.660) e 30,0% dos eventos de near miss (11.263 de 37.562), enquanto a avaliação se restringe a anos posteriores. As associações aprendidas nesses dois anos podem refletir condições próprias da pandemia, como a gravidade da covid-19 na gestação e no puerpério e a reorganização dos serviços. O ano não foi incluído entre as variáveis, e o desempenho sem 2020 e 2021 no ajuste não foi avaliado.

## Execução

Ordem dos notebooks:

1. `campos_01_completude` → `campos_02_analises_complementares`;
2. `near_miss/01_extracao_rd_sp_healthbr` → `near_miss/02_desfecho_rotulos_por_aih` → `predicao/03_coorte_amostra` → `predicao/04_preditores_modelo` → `predicao/05_desempenho_contribuicao`.

`campos_02` depende também dos rótulos do `near_miss/02`. Cada notebook termina com uma verificação que compara os números com os valores publicados nesta versão do repositório e avisa quando diferem, sem interromper a execução.

**No Google Colab** (ambiente para o qual os notebooks foram escritos):

1. Cadastre as credenciais da PCDaS nos segredos do Colab, com os nomes `PCDAS_USER` e `PCDAS_PWD`.
2. Ajuste, na célula de configuração, a pasta do Google Drive em que os resultados serão gravados.
3. Execute os notebooks na ordem acima.

**No computador:**

```bash
pip install -r requirements.txt
export PCDAS_USER=...   # no PowerShell: $env:PCDAS_USER = "..."
export PCDAS_PWD=...
python scripts/executar_notebook.py notebooks/campos_01_completude.ipynb
python scripts/executar_notebook.py notebooks/campos_02_analises_complementares.ipynb
# predição: dados intermediários em PASTA_PREDICAO (padrão dados/predicao/), fora do repositório
export PASTA_PREDICAO=dados/predicao   # opcional
export MORBIDADE_NM=dados/sih_sp_manejo/morbidade_nakamura   # saída do near_miss/02
python scripts/executar_notebook.py notebooks/predicao/03_coorte_amostra.ipynb
python scripts/executar_notebook.py notebooks/predicao/04_preditores_modelo.ipynb
python scripts/executar_notebook.py notebooks/predicao/05_desempenho_contribuicao.ipynb
```

Os resultados são gravados em `resultados/`. O notebook 01 faz cerca de 5 mil consultas à PCDaS e leva de 2 a 3 horas. Na predição, a extração do 03 leva algumas horas, e o cálculo dos valores SHAP no 05, cerca de 40 minutos por modelo. Os arquivos intermediários da predição (amostra, preditores, predições por internação e modelos ajustados) contêm dados por internação e não vão para o repositório; só os resultados agregados do 05 são gravados em `resultados/predicao/`.

O índice da PCDaS é atualizado à medida que novas competências são processadas. Por isso, cada execução grava, junto com os resultados, a data e a hora da extração e a versão do Elasticsearch. Os anos mais recentes podem aumentar em execuções posteriores, porque AIH de competências recentes continuam a ser incorporadas.

Dependências: Python 3, `pandas`, `numpy`, `pyarrow` e `elasticsearch==7.16`; na predição, também `duckdb`, `scikit-learn==1.6.1`, `shap==0.54.1`, `joblib` e `matplotlib` (ver [`requirements.txt`](requirements.txt)). A versão do scikit-learn é fixada porque outra versão pode alterar o ajuste do gradient boosting.

## Normas pertinentes

Normas que definem os campos avaliados ou alteram seu preenchimento no período. A lista completa, com cópias locais e SHA-256, está no repositório [`sih-sus-analises`](https://github.com/marcelaqs/sih-sus-analises/tree/main/normas).

| Norma | Data | Assunto | Campos |
| --- | --- | --- | --- |
| [Lei nº 9.263](https://www.planalto.gov.br/ccivil_03/leis/l9263.htm) | 12/01/1996 | Planejamento familiar; condições para a esterilização voluntária | `NUM_FILHOS`, `INSTRU`, `CONTRACEP1`, `CONTRACEP2`, `CID_NOTIF` |
| [Portaria GM/MS nº 2.418](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2005/prt2418_02_12_2005.html) | 02/12/2005 | Acompanhante da mulher no parto (Lei nº 11.108/2005); cobrança das diárias na AIH | `DIAR_ACOM` |
| [Portaria SAS/MS nº 718](ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Portarias/portaria2006/PT-718.htm) | 28/09/2006 | Obrigatoriedade da CID da causa da morte quando o motivo de saída é óbito | `CID_MORTE` |
| [Portaria SAS/MS nº 719](https://bvsms.saude.gov.br/bvs/saudelegis/sas/2007/prt0719_28_12_2007.html) | 28/12/2007 | Inclusão de raça/cor (01 a 05 e 99) no SIH; tabela de motivo de saída/permanência | `RACA_COR`, `COBRANCA` |
| [Portaria SAS/MS nº 472](ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Portarias/portaria2008/PT-SAS-472-2008.pdf) | 22/08/2008 | Mês de produção e de processamento; prazos de apresentação e reapresentação da AIH | `ANO_CMPT`, `MES_CMPT` |
| [Portaria SAS/MS nº 508](https://bvsms.saude.gov.br/bvs/saudelegis/sas/2010/prt0508_28_09_2010.html) | 28/09/2010 | Inclusão de etnia, exigida quando raça/cor é indígena | `ETNIA` |
| [Portaria SAS/MS nº 1.134](https://bvsms.saude.gov.br/bvs/saudelegis/sas/2014/prt1134_23_10_2014.html) | 23/10/2014 | Dados cadastrais da AIH consumidos do CADSUS quando o Cartão Nacional de Saúde é informado | `RACA_COR`, `NASC`, `MUNIC_RES` |
| [Portaria SAS/MS nº 1.324](https://bvsms.saude.gov.br/bvs/saudelegis/sas/2014/prt1324_27_11_2014.html) | 27/11/2014 | Definição de diagnóstico principal e secundário; campos de CID secundário; fim da crítica de compatibilidade entre procedimento e diagnóstico | `DIAG_PRINC`, `DIAGSEC1`–`DIAGSEC9`, `TPDISEC1`–`TPDISEC9`, `CID_MORTE`, `CID_ASSO` |
| [Nota Técnica SIHD2 nº 001](ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Manuais/SIHD2_NotaTecnica_2015-001.pdf) | 25/08/2015 | Bloqueio de homônimos restrito a AIH sem Cartão Nacional de Saúde | `HOMONIMO` |
| [Portaria SAS/MS nº 298](https://bvsms.saude.gov.br/bvs/saudelegis/sas/2019/prt0298_06_03_2019.html) | 01/03/2019 | Reclassificação de UTI tipo I como Unidade de Cuidados Intermediários | `UTI_MES_TO`, `MARCA_UTI`, `VAL_UCI`, `MARCA_UCI` |
| [Portaria de Consolidação SAES/MS nº 1](https://bvsms.saude.gov.br/bvs/saudelegis/saes/2022/prc0001_31_03_2022_comp.html) | 22/02/2022 | Regulamento da AIH e dos sistemas SIA e SIH | todos |
| [Lei nº 14.443](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/l14443.htm) | 02/09/2022 | Altera a Lei nº 9.263/1996; permite a laqueadura durante o parto; em vigor desde março de 2023 | `NUM_FILHOS`, `INSTRU`, `CONTRACEP1`, `CONTRACEP2`, `CID_NOTIF`, `PROC_REA` |
| [Informe DATASUS à CIT](https://www.conass.org.br/wp-content/uploads/2023/03/4.-c-Demanda-rac%CC%A7a-cor.pdf) | 30/03/2023 | A partir da competência de abril de 2023, SIA e SIH deixam de aceitar raça/cor 99 | `RACA_COR` |

## Limitações do SIH-SUS medidas neste projeto

As limitações do SIH-SUS para análises epidemiológicas, com a norma de origem de cada uma, estão no repositório [`sih-sus-analises`](https://github.com/marcelaqs/sih-sus-analises). Este projeto mede várias delas nas internações para o parto:

| Achado deste projeto | Nota em sih-sus-analises |
| --- | --- |
| Raça/cor: o código 99 cai de 20,0% em 2022 para 2,7% em 2023 e zero depois; no total do Brasil, a categoria parda absorve a maior parte, mas o excesso de parda em relação à redistribuição proporcional não se repete entre as UFs (positivo em 13, negativo em 14) | [05](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/05-ignorado-falso.md), [12](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/12-raca-cor-no-tempo.md) |
| Campos vazios ou constantes nas internações para o parto; número de filhos, escolaridade e contracepção preenchidos só na laqueadura | [09](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/09-campos-vazios-obstetricia.md) |
| Procedimento realizado é o faturado (laqueadura no `PROC_REA`) | [08](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/08-procedimento-faturado.md) |
| Diagnóstico secundário ausente na maioria dos estabelecimentos e associado à frequência de near miss | [15](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/15-diagnostico-sem-critica.md) |
| Óbito na internação para o parto (campo `MORTE` = 1), comparado aos óbitos maternos em hospital no SIM. A razão SIH/SIM não mede sub-registro, porque o SIM inclui a rede privada, o aborto, a gestação e o puerpério; como o SIH deveria ser um subconjunto do SIM, razão acima de 1 pode indicar erro no registro do óbito no SIH-SUS ou classificação incorreta do óbito materno no SIM (Tocantins em cinco anos, até 4,8; Goiás em 2023 e 2024; Distrito Federal em 2022) | [04](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/04-obito-materno-motivos.md), [11](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/11-causa-do-obito.md) |
| Campos de UTI e de diárias com zero como valor válido | [07](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/07-uti-disponibilidade.md), [13](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/13-diarias-acompanhante.md), [14](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/14-diarias-nao-sao-permanencia.md) |

## Relação com outros repositórios

- [`sih-sus-analises`](https://github.com/marcelaqs/sih-sus-analises): limitações do SIH-SUS para análises epidemiológicas em geral, com a norma de origem de cada uma (ver a seção anterior).
- [`omnisus`](https://github.com/raphaelfh/omnisus): dicionário e layouts dos arquivos do SIH-SUS, usados para a lista de campos e para os códigos de cada campo.
- [`healthbr-data`](https://github.com/SidneyBissoli/healthbr-data) (Bissoli, 2026): espelho em Parquet dos arquivos do DATASUS, fonte dos arquivos SP usados na definição do near miss.

## Como citar

O repositório pode ser citado sozinho. O DOI abaixo aponta sempre para a versão mais recente, e cada versão tem também um DOI próprio na página do Zenodo.

> Soares MQ, Reami ER, Souza LGA, Machado RCG, Chiavegatto Filho ADP. Adequação do Sistema de Informações Hospitalares do Sistema Único de Saúde à análise e à predição de desfechos maternos: avaliação da qualidade dos dados nas internações para o parto, Brasil, 2015-2025 [software]. Zenodo; 2026. https://doi.org/10.5281/zenodo.25398397

Quando o artigo correspondente for publicado, cite o artigo para os resultados e este repositório para o código e as tabelas. Os metadados de citação estão em [`CITATION.cff`](CITATION.cff).

## Referências

1. Bissoli SSP. healthbr-data: redistribution of Brazilian public health data [Internet]. 2026. https://github.com/SidneyBissoli/healthbr-data
2. Correa HFS, Domingues RMSM, Pina MF. Análise espacial da morbimortalidade materna em usuárias do Sistema Único de Saúde no Município do Rio de Janeiro, Brasil, 2014-2016. Cad Saude Publica. 2023;39(9):e00247322. https://doi.org/10.1590/0102-311XPT247322
3. Fiske A, Blacker S, Geneviève LD, Willem T, Fritzsche MC, Buyx A, et al. Weighing the benefits and risks of collecting race and ethnicity data in clinical settings for medical artificial intelligence. Lancet Digit Health. 2025;7(4):e286-94. https://doi.org/10.1016/j.landig.2025.01.003
4. King G, Zeng L. Logistic regression in rare events data. Polit Anal. 2001;9(2):137-63. https://doi.org/10.1093/oxfordjournals.pan.a004868
5. Lundberg SM, Lee SI. A unified approach to interpreting model predictions. In: Advances in Neural Information Processing Systems 30; 2017. p. 4765-74. https://papers.nips.cc/paper/7062-a-unified-approach-to-interpreting-model-predictions
6. Marques JA, Domingues RMSM, Dias MAB, Coeli CM, Pinheiro RS, Saraceni V. Predictive factors for recording the death of women of childbearing age in the Hospital Information System (SIH/SUS), Brazil, 2012-2020. Rev Bras Epidemiol. 2024;27:e240051. https://doi.org/10.1590/1980-549720240051
7. Nakamura-Pereira M, Mendes-Silva W, Dias MAB, Reichenheim ME, Lobato G. Sistema de Informações Hospitalares do Sistema Único de Saúde (SIH-SUS): uma avaliação do seu desempenho para a identificação do near miss materno. Cad Saude Publica. 2013;29(7):1333-45. https://doi.org/10.1590/S0102-311X2013000700008
8. Pedregosa F, Varoquaux G, Gramfort A, Michel V, Thirion B, Grisel O, et al. Scikit-learn: machine learning in Python. J Mach Learn Res. 2011;12:2825-30. https://jmlr.org/papers/v12/pedregosa11a.html
9. Pedroso M. SIH [conjunto de dados]. Synapse; 2021. https://doi.org/10.7303/SYN26343713
10. Ranzani OT, Marinho MF, Bierrenbach AL. Usefulness of the Hospital Information System for maternal mortality surveillance in Brazil. Rev Bras Epidemiol. 2023;26:e230007. https://doi.org/10.1590/1980-549720230007
11. Soares MQ, Souza LGA, Franco FO, Chiavegatto Filho ADP. Qualidade dos dados de raça/cor nos sistemas de informação de saúde e seus impactos na equidade do SUS: uma revisão integrativa. In: Anais do 10º Congresso Brasileiro de Ciências Sociais e Humanas em Saúde; 2026; Manaus. Campinas: Galoá; 2026. https://proceedings.science/proceedings/cshs-2026/paper/237600
12. Van Calster B, McLernon DJ, van Smeden M, Wynants L, Steyerberg EW. Calibration: the Achilles heel of predictive analytics. BMC Med. 2019;17(1):230. https://doi.org/10.1186/s12916-019-1466-7

As normas citadas estão na seção Normas pertinentes.

## Autoria e financiamento

- Marcela Quaresma Soares
- Elderclei Regis Reami
- Letícia Gabrielle de Assis Souza
- Rafaela Cristina Gomes Machado
- Alexandre Dias Porto Chiavegatto Filho

Laboratório de Big Data e Análise Preditiva em Saúde (LABDAPS), Faculdade de Saúde Pública da Universidade de São Paulo.

> O presente trabalho faz parte do projeto de pós-doutorado de Marcela Quaresma Soares e foi realizado com apoio da Fundação de Amparo à Pesquisa do Estado de São Paulo (FAPESP), Brasil. Processo nº 2024/07552-3.

## Licença

Código: MIT. Textos e tabelas de resultados: CC BY 4.0. Veja [`LICENSE`](LICENSE). As normas citadas são documentos públicos.
