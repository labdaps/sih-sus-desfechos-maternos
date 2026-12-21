# sih-sus-desfechos-maternos

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25398397.svg)](https://doi.org/10.5281/zenodo.25398397)

Adequação do Sistema de Informações Hospitalares do Sistema Único de Saúde à análise e à predição de desfechos maternos: avaliação da qualidade dos dados nas internações para o parto, Brasil, 2015-2025.

Este repositório contém o código das análises do artigo de mesmo tema. O estudo avalia, campo a campo e ano a ano, o preenchimento da Autorização de Internação Hospitalar (AIH) nas internações para o parto, a estabilidade dos desfechos maternos registrados no sistema (óbito hospitalar e near miss materno) e o efeito de mudanças normativas sobre os registros. O objetivo é identificar o que o SIH-SUS já permite analisar sobre a saúde materna e o que precisaria ser preenchido ou incluído para que o sistema sustente análises individuais, no contexto da transformação digital do SUS.

## Dados

| Item | Descrição |
| --- | --- |
| Fonte | SIH-SUS, AIH reduzida (arquivos RD), DATASUS |
| Acesso | Plataforma de Ciência de Dados aplicada à Saúde ([PCDaS/ICICT/Fiocruz](https://pcdas.icict.fiocruz.br/)), índice `datasus-sih` |
| Período | internações com data de internação de 1º de janeiro de 2015 a 31 de dezembro de 2025 |
| População | internações para o parto de mulheres de 10 a 49 anos (20.420.860 internações na execução de referência) |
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
| [`criterios/codigos_morbidade_materna_revisado_nakamura.csv`](criterios/codigos_morbidade_materna_revisado_nakamura.csv) | Planilha de critérios (CID e procedimentos), a partir de Nakamura-Pereira et al. (2013) e Correa et al. (2023) | |
| [`resultados/`](resultados/) | Tabelas produzidas pelos notebooks (CSV), com dados agregados | |
| [`scripts/executar_notebook.py`](scripts/executar_notebook.py) | Executa um notebook fora do Colab e grava as saídas no próprio arquivo | |

### Definição do near miss

A análise de near miss de `campos_02` usa os rótulos por AIH da definição composta `def_nm_sem_dxprinc_sem_uti`: near miss por diagnóstico secundário ou por procedimento, sem a via do diagnóstico principal e sem as diárias de UTI. Os rótulos são produzidos pelos dois notebooks de [`notebooks/near_miss/`](notebooks/near_miss/), que devem ser executados antes:

1. `01_extracao_rd_sp_healthbr` baixa do healthbr-data os arquivos RD e SP das 27 UF, de 2015 a 2025, e a tabela SIGTAP. Requer as credenciais de acesso ao healthbr-data nos segredos do Colab (`HEALTHBR_KEY_ID` e `HEALTHBR_SECRET`).
2. `02_desfecho_rotulos_por_aih` aplica a planilha de [`criterios/`](criterios/) aos diagnósticos do RD e aos procedimentos do SP e grava uma linha por AIH em `por_aih/`. A planilha deve ser copiada para a pasta `criterios/` da saída do notebook 01 no Google Drive. A versão usada no artigo tem SHA-256 começando por `f0b9861ddc64`, valor que o notebook grava em `config_rotulos.json`. A execução de referência resultou em 25.993.928 AIH obstétricas com registro no SP e 401.785 AIH com near miss.

Os rótulos cobrem o Brasil inteiro (as 27 unidades da federação, de 2015 a 2025). `campos_02` não refaz a definição: lê os rótulos da pasta `por_aih/` no Google Drive ou, fora do Colab, de `dados/rotulos_sp.parquet`. Os rótulos e os microdados não estão no repositório. Os notebooks de `near_miss/` citam um notebook 03 (coorte e amostra para a predição), que pertence a outro estudo e não faz parte deste repositório.

### Predição: importância das variáveis

Os modelos de predição (*gradient boosting*) foram ajustados em níveis de informação crescentes. A importância de cada variável foi medida por valores SHAP, calculados com o explicador por permutação numa amostra de 3.000 internações do conjunto de teste e ponderados para representar a coorte de teste. O notebook confere que, em cada internação, a soma dos valores SHAP reproduz o logito predito. Aqui estão os resultados para o desfecho composto (`def_nm_sem_dxprinc_sem_uti` ou óbito) e para o óbito, em dois níveis: o de admissão (nível 0) e o com todas as informações da AIH (nível 4).

| Caminho | Conteúdo |
| --- | --- |
| [`notebooks/predicao/11_modelos_contribuicao_shap.ipynb`](notebooks/predicao/11_modelos_contribuicao_shap.ipynb) | Cálculo dos valores SHAP e da tabela e da figura (lê os modelos ajustados nas etapas anteriores da predição, que não fazem parte deste repositório) |
| [`resultados/shap_importancia_rotulada.csv`](resultados/shap_importancia_rotulada.csv) | Média do valor SHAP absoluto e proporção (%) de cada variável, por desfecho e nível |
| [`resultados/figura_shap_barras.png`](resultados/figura_shap_barras.png) | Dez variáveis de maior contribuição em cada nível, desfecho composto e óbito lado a lado |

![Importância das variáveis (SHAP)](resultados/figura_shap_barras.png)

- **No nível de admissão**, as características do estabelecimento predominam. Para o desfecho composto, a UF do estabelecimento responde por 25,7% e o registro de UTI no estabelecimento por 19,4%. Para o óbito, a idade (19,1%) e o registro de UTI (17,8%) vêm primeiro.
- **No nível 4**, os dias de permanência (18,0% no composto, 24,5% no óbito) e a UF do estabelecimento lideram. Essas variáveis registram o que aconteceu depois da admissão, de modo que a contribuição delas reflete informação do encerramento da internação, e não risco na admissão.
- SHAP descreve o modelo, não causas. A contribuição alta de características do estabelecimento indica que o modelo distingue serviços, e não necessariamente o risco de cada mulher.

## Execução

**No Google Colab** (ambiente para o qual os notebooks foram escritos):

1. Cadastre as credenciais da PCDaS nos segredos do Colab, com os nomes `PCDAS_USER` e `PCDAS_PWD`.
2. Ajuste, na célula de configuração, a pasta do Google Drive em que os resultados serão gravados.
3. Execute `campos_01_completude.ipynb` e, em seguida, `campos_02_analises_complementares.ipynb`.

**No computador:**

```bash
pip install -r requirements.txt
export PCDAS_USER=...   # no PowerShell: $env:PCDAS_USER = "..."
export PCDAS_PWD=...
python scripts/executar_notebook.py notebooks/campos_01_completude.ipynb
python scripts/executar_notebook.py notebooks/campos_02_analises_complementares.ipynb
```

Os resultados são gravados em `resultados/`. O notebook 01 faz cerca de 5 mil consultas à PCDaS e leva de 2 a 3 horas.

O índice da PCDaS é atualizado à medida que novas competências são processadas. Por isso, cada execução grava, junto com os resultados, a data e a hora da extração e a versão do Elasticsearch. Os anos mais recentes podem aumentar em execuções posteriores, porque AIH de competências recentes continuam a ser incorporadas.

Dependências: Python 3, `pandas`, `numpy`, `pyarrow` e `elasticsearch==7.16` (ver [`requirements.txt`](requirements.txt)).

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
| Óbito na internação para o parto (campo `MORTE` = 1), comparado aos óbitos maternos em hospital no SIM. A razão SIH/SIM não mede sub-registro, porque o SIM inclui a rede privada, o aborto, a gestação e o puerpério; como o SIH deveria ser um subconjunto do SIM, razão acima de 1 indica registro errado de óbito no SIH (Tocantins em cinco anos, até 4,8; Goiás em 2023 e 2024; Distrito Federal em 2022) | [04](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/04-obito-materno-motivos.md), [11](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/11-causa-do-obito.md) |
| Campos de UTI e de diárias com zero como valor válido | [07](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/07-uti-disponibilidade.md), [13](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/13-diarias-acompanhante.md), [14](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/14-diarias-nao-sao-permanencia.md) |

## Relação com outros repositórios

- [`sih-sus-analises`](https://github.com/marcelaqs/sih-sus-analises): limitações do SIH-SUS para análises epidemiológicas em geral, com a norma de origem de cada uma (ver a seção anterior).
- [`omnisus`](https://github.com/raphaelfh/omnisus): dicionário e layouts dos arquivos do SIH-SUS, usados para a lista de campos e para os códigos de cada campo.
- [`healthbr-data`](https://github.com/SidneyBissoli/healthbr-data) (Bissoli, 2026): espelho em Parquet dos arquivos do DATASUS, fonte dos arquivos SP usados na definição do near miss.

## Como citar

Até a publicação do artigo, cite o repositório:

> Soares MQ, Reami ER, Souza LGA, Chiavegatto Filho ADP. sih-sus-desfechos-maternos [código]. Zenodo; 2026. https://doi.org/10.5281/zenodo.25398397

Os metadados de citação estão em [`CITATION.cff`](CITATION.cff).

## Autoria e financiamento

Marcela Quaresma Soares, Elderclei Regis Reami, Letícia Gabrielle de Assis Souza e Alexandre Dias Porto Chiavegatto Filho. Laboratório de Big Data e Análise Preditiva em Saúde (LABDAPS), Faculdade de Saúde Pública da Universidade de São Paulo.

Marcela Quaresma Soares recebe bolsa de pós-doutorado da Fundação de Amparo à Pesquisa do Estado de São Paulo (FAPESP), processo nº 2024/07552-3.

## Licença

Código: MIT. Textos e tabelas de resultados: CC BY 4.0. Veja [`LICENSE`](LICENSE). As normas citadas são documentos públicos.
