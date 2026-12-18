# sih-sus-desfechos-maternos

Variáveis do Sistema de Informações Hospitalares do SUS (SIH-SUS) para a análise de desfechos maternos: avaliação nas internações para o parto, Brasil, 2015–2025.

Este repositório contém o código das análises do artigo de mesmo tema. O estudo avalia, campo a campo e ano a ano, o preenchimento da Autorização de Internação Hospitalar (AIH) nas internações para o parto, a estabilidade dos desfechos maternos registrados no sistema (óbito hospitalar e near miss materno) e o efeito de mudanças normativas sobre os registros. O objetivo é identificar o que o SIH-SUS já permite analisar sobre a saúde materna e o que precisaria ser preenchido ou incluído para que o sistema sustente análises individuais, no contexto da transformação digital do SUS.

**Situação:** artigo em preparação (dezembro de 2026).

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
| [`notebooks/campos_01_completude.ipynb`](notebooks/campos_01_completude.ipynb) | Preenchimento dos 114 campos por ano, classificação dos campos (inexistente, desativado, condicional, sem informação, informativo) e mudanças no período | Tabela 2 e material suplementar |
| [`notebooks/campos_02_analises_complementares.ipynb`](notebooks/campos_02_analises_complementares.ipynb) | Campos sobre a mulher e laqueadura tubária; diagnóstico secundário e near miss por estabelecimento; óbito materno no SIH-SUS e no SIM por unidade da federação; raça/cor antes e depois da eliminação do código "sem informação" | Seções de resultados e discussão |
| [`resultados/`](resultados/) | Tabelas produzidas pelos notebooks (CSV), com dados agregados | |
| [`scripts/executar_notebook.py`](scripts/executar_notebook.py) | Executa um notebook fora do Colab e grava as saídas no próprio arquivo | |

A análise de near miss do segundo notebook usa os rótulos por AIH produzidos na etapa de definição do desfecho (`02_desfecho_rotulos_por_aih`), na definição composta `def_nm_sem_dxprinc_sem_uti`. Essa etapa combina os diagnósticos do RD com os procedimentos do SP, obtidos do healthbr-data (`01_extracao_rd_sp_healthbr`). A definição não é refeita no notebook. Os rótulos cobrem o Brasil inteiro (as 27 unidades da federação, de 2015 a 2025), e a análise de near miss é feita em todas elas.

Os rótulos não estão no repositório. O notebook 02 os lê de `dados/rotulos_sp.parquet` ou, no Colab, da pasta `por_aih/` no Google Drive.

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
| Óbito materno na internação para o parto, pelos motivos de saída 61 a 67, comparado ao SIM. A razão SIH/SIM não mede sub-registro, porque o SIM inclui a rede privada, o aborto, a gestação e o puerpério; como o SIH deveria ser um subconjunto do SIM, razão acima de 1 indica registro errado de óbito no SIH (Tocantins em cinco anos, até 4,8; Goiás em 2023 e 2024; Distrito Federal em 2022) | [04](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/04-obito-materno-motivos.md), [11](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/11-causa-do-obito.md) |
| Campos de UTI e de diárias com zero como valor válido | [07](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/07-uti-disponibilidade.md), [13](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/13-diarias-acompanhante.md), [14](https://github.com/marcelaqs/sih-sus-analises/blob/main/limitacoes/14-diarias-nao-sao-permanencia.md) |

## Relação com outros repositórios

- [`sih-sus-analises`](https://github.com/marcelaqs/sih-sus-analises): limitações do SIH-SUS para análises epidemiológicas em geral, com a norma de origem de cada uma (ver a seção anterior).
- [`omnisus`](https://github.com/raphaelfh/omnisus): dicionário e layouts dos arquivos do SIH-SUS, usados para a lista de campos e para os códigos de cada campo.
- [`healthbr-data`](https://github.com/SidneyBissoli/healthbr-data) (Bissoli, 2026): espelho em Parquet dos arquivos do DATASUS, fonte dos arquivos SP usados na definição do near miss.

## Como citar

Até a publicação do artigo, cite o repositório:

> Soares MQ, Reami ER, Souza LGA, Chiavegatto Filho ADP. sih-sus-desfechos-maternos: variáveis do SIH-SUS para a análise de desfechos maternos, Brasil, 2015–2025 [código]. São Paulo: LABDAPS, Faculdade de Saúde Pública da USP; 2026. Disponível em: https://github.com/labdaps/sih-sus-desfechos-maternos

Os metadados de citação estão em [`CITATION.cff`](CITATION.cff). Depois do primeiro release, o DOI do Zenodo será acrescentado aqui.

## Autoria e financiamento

Marcela Quaresma Soares, Elderclei Regis Reami, Letícia Gabrielle de Assis Souza e Alexandre Dias Porto Chiavegatto Filho. Laboratório de Big Data e Análise Preditiva em Saúde (LABDAPS), Faculdade de Saúde Pública da Universidade de São Paulo.

Marcela Quaresma Soares recebe bolsa de pós-doutorado da Fundação de Amparo à Pesquisa do Estado de São Paulo (FAPESP), processo nº 2024/07552-3.

## Licença

Código: MIT. Textos e tabelas de resultados: CC BY 4.0. Veja [`LICENSE`](LICENSE). As normas citadas são documentos públicos.
