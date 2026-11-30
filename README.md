# COMPUTAÇÃO APLICADA A PROBLEMAS EM HUMANIDADES DIGITAIS

**Carga horária:** 60 horas
**Duração:** 4 meses
**Distribuição sugerida:** 15 semanas, com 4 horas semanais
**Nível:** Mestrado
**Natureza:** Teórico-prática
**Pré-requisitos:** Não há. Conhecimentos básicos de programação e estatística serão desenvolvidos ao longo da disciplina.

**Apresentações:** consulte o [guia dos slides](slides/README.md). As
apresentações seguem uma sequência baseada em exemplos, aplicações visuais,
atividades e referências acadêmicas.

## 1. Ementa

Formulação e resolução de problemas de pesquisa em Humanidades Digitais por meio de métodos computacionais e quantitativos. Construção, organização, documentação e preparação de bases constituídas por textos, metadados, indicadores e registros estruturados. Análise exploratória, visualização, comparação de grupos e documentos, investigação de associações, classificação, agrupamento, extração de informações e análise de relações. Introdução a modelos estatísticos, aprendizado de máquina, representações vetoriais de texto e redes. Integração entre evidências quantitativas e interpretação humanística. Avaliação de resultados, incerteza, validade, viés, ética, reprodutibilidade e comunicação científica.

---

## 2. Objetivo geral

Capacitar o estudante a transformar uma questão de pesquisa das Humanidades em um problema computacional, construir ou selecionar uma base de dados adequada, aplicar métodos quantitativos e computacionais básicos, avaliar criticamente os resultados e produzir uma interpretação metodologicamente fundamentada.

---

## 3. Objetivos específicos

Ao final da disciplina, o estudante deverá ser capaz de:

1. formular perguntas de pesquisa passíveis de investigação computacional;
2. distinguir finalidades descritivas, explicativas e preditivas e reconhecer estruturas analíticas comparativas, associativas, classificatórias e relacionais;
3. definir unidade de análise, variáveis, categorias e corpus;
4. organizar bases contendo textos, metadados e dados numéricos;
5. realizar limpeza, transformação, integração e documentação de dados;
6. explorar dados por meio de estatísticas, visualizações e análise textual;
7. comparar grupos, períodos, documentos e coleções;
8. aplicar métodos introdutórios de regressão, classificação e agrupamento;
9. extrair entidades e relações de documentos;
10. avaliar resultados quantitativa e qualitativamente;
11. reconhecer limitações, vieses e incertezas;
12. desenvolver uma investigação computacional reprodutível.

---

## 4. Competências desenvolvidas

A disciplina busca desenvolver cinco competências centrais:

### 4.1 Formulação

Transformar uma questão humanística ampla em perguntas observáveis e computacionalmente tratáveis.

### 4.2 Construção de dados

Selecionar fontes, construir corpora, organizar variáveis, documentar metadados e integrar bases.

### 4.3 Análise

Empregar métodos exploratórios, estatísticos, textuais e relacionais compatíveis com a pergunta.

### 4.4 Avaliação

Analisar erros, incertezas, validade, robustez e adequação das conclusões.

### 4.5 Interpretação

Relacionar os resultados computacionais ao contexto histórico, social, linguístico, cultural ou político investigado.

---

# 5. Conteúdo programático orientado por problemas

## Unidade 1 — Como transformar uma questão das Humanidades em um problema computacional?

### Problema orientador

Como representar computacionalmente um fenômeno histórico, social, linguístico ou cultural sem reduzir indevidamente sua complexidade?

### Conteúdos

1. Humanidades Digitais e pesquisa orientada por dados.
2. Finalidades descritivas, explicativas e preditivas; estruturas analíticas comparativas e associativas.
3. Conceitos teóricos e operacionalização.
4. Unidade de análise.
5. População, amostra e corpus.
6. Variáveis, categorias, documentos e metadados.
7. Dados estruturados, semiestruturados e não estruturados.
8. Evidência computacional e interpretação humanística.
9. Limites da quantificação e da automação.

### Produto da unidade

Formulação inicial da pergunta de pesquisa do projeto da disciplina.

---

## Unidade 2 — Como construir uma base adequada à pergunta?

### Problema orientador

Quais dados são necessários e como saber se eles representam adequadamente o fenômeno investigado?

### Conteúdos

1. Delimitação da população e do corpus.
2. Critérios de inclusão e exclusão.
3. Representatividade e cobertura.
4. Fontes primárias e secundárias.
5. Dados governamentais, institucionais e documentais.
6. Metadados.
7. Dicionário de dados.
8. Identificadores.
9. Proveniência.
10. Viés de seleção.
11. Ausências e silêncios documentais.
12. Aspectos éticos e legais da coleta.

**Aprofundamento transversal:** princípios FAIR e CARE e documentação do ciclo
de vida por meio de uma adaptação crítica de *Datasheets for Datasets* às
Humanidades Digitais.

### Produto da unidade

Protocolo da base com fontes, unidades de análise, critérios de seleção,
cobertura, proveniência, governança, condições de reuso e documentação do ciclo
de vida.

---

## Unidade 3 — Como transformar fontes em dados analisáveis?

### Problema orientador

Como preparar documentos e registros produzidos em formatos diferentes?

### Conteúdos

1. Estrutura tabular.
2. Formatos CSV, planilhas, JSON, XML, TXT e PDF.
3. Extração de texto de documentos.
4. Introdução ao reconhecimento óptico de caracteres.
5. Importação de bases públicas.
6. Dados em formatos largo e longo.
7. Limpeza de valores e categorias.
8. Padronização de nomes, datas e códigos.
9. Detecção de duplicatas.
10. Valores ausentes.
11. Junção de tabelas.
12. Integração entre textos, metadados e indicadores.
13. Organização de projetos em notebooks.

### Produto da unidade

Primeira versão processável da base utilizada no projeto.

---

## Unidade 4 — Como conhecer uma base antes de aplicar modelos?

### Problema orientador

Como obter uma visão inicial dos padrões, diferenças, erros e limitações presentes nos dados?

### Conteúdos quantitativos

1. Tipos de variáveis.
2. Frequências e proporções.
3. Média, mediana e moda.
4. Quartis, variância e desvio-padrão.
5. Distribuições.
6. Valores extremos.
7. Tabelas de contingência.

### Conteúdos textuais

1. Tokenização.
2. Normalização.
3. Frequência de palavras.
4. Frequência relativa.
5. Concordâncias.
6. N-gramas.
7. Colocações.
8. Vocabulário e diversidade lexical.

### Visualização

1. Gráficos de barras.
2. Histogramas.
3. Boxplots.
4. Gráficos de dispersão.
5. Gráficos temporais.
6. Visualizações de frequências textuais.

### Produto da unidade

Relatório exploratório contendo tabelas, visualizações e hipóteses iniciais.

---

## Unidade 5 — Como comparar grupos, períodos e documentos?

### Problema orientador

Como verificar se grupos sociais, instituições, períodos ou documentos apresentam diferenças relevantes?

### Conteúdos quantitativos

1. Comparação de médias, medianas e proporções.
2. Diferenças absolutas e relativas.
3. Variabilidade amostral.
4. Intervalos de confiança.
5. Introdução aos testes de hipótese.
6. Tamanho de efeito.
7. Significância estatística e relevância substantiva.

### Conteúdos textuais

1. Bag of Words.
2. Matriz documento-termo.
3. TF-IDF.
4. Similaridade de Jaccard.
5. Similaridade de cosseno.
6. Distância de edição.
7. Comparação entre autores, períodos e coleções.
8. Identificação de documentos semelhantes.
9. Comparação de versões.

### Questões críticas

1. O que significa considerar dois grupos diferentes?
2. O que significa considerar dois textos semelhantes?
3. Como a escolha da medida altera a conclusão?
4. Uma diferença estatística é necessariamente relevante?

### Produto da unidade

Análise comparativa entre ao menos dois grupos, períodos ou subconjuntos documentais.

---

## Unidade 6 — Como investigar relações entre características?

### Problema orientador

Como verificar se variáveis, palavras, pessoas, instituições ou conceitos estão relacionados?

### Conteúdos quantitativos

1. Tabelas cruzadas.
2. Associação entre variáveis categóricas.
3. Correlação de Pearson.
4. Correlação de Spearman.
5. Gráficos de dispersão.
6. Correlação espúria.
7. Variáveis de confusão.
8. Correlação e causalidade.

### Conteúdos textuais e relacionais

1. Coocorrência de palavras.
2. Coocorrência de entidades.
3. Relações entre pessoas e instituições.
4. Construção de matrizes de relação.
5. Introdução aos grafos.
6. Nós, arestas, pesos e atributos.
7. Redes de correspondência, citação e personagens.
8. Centralidade e comunidades.

### Produto da unidade

Análise de uma associação quantitativa ou de uma rede construída a partir da base.

---

## Unidade 7 — O que queremos prever? A escolha entre regressão e classificação

### Problema orientador

Como transformar uma pergunta de Humanidades Digitais em uma tarefa de previsão com resposta observável e erro interpretável?

### Conteúdos

1. Uso pretendido da previsão, unidade de análise, variável de resposta e preditores disponíveis no momento de uso.
2. Resposta numérica e resposta categórica. Escolha entre regressão e classificação a partir da questão e das consequências da decisão.
3. Diferença entre valor observado, número estimado, probabilidade e classe atribuída. Papel de um limiar na passagem da probabilidade à classe.
4. Definições, escalas, cobertura e construção dos rótulos. Consequências de converter uma medida numérica em categorias.
5. Diferença entre prever casos novos, explicar a saída de um modelo e sustentar uma afirmação causal.
6. Especificação da tarefa e identificação dos insumos e evidências que ainda faltam para modelar e avaliar.

### Aplicações possíveis

* estimar tempo de revisão de transcrições e encaminhar textos que exigem revisão especializada;
* estimar a taxa de equipamentos culturais e classificar a presença de biblioteca;
* estimar um resultado educacional numérico ou classificar permanência e evasão.

### Produto da unidade

Ficha de especificação da tarefa, com pergunta, uso pretendido, unidade, resposta, preditores, justificativa da escolha e descrição do que constituiria um erro relevante.

---

## Unidade 8 — Como ajustar modelos e avaliar seus erros em casos novos?

### Problema orientador

Como ajustar modelos de regressão ou classificação e descobrir o que eles acertam, onde erram e em que condições podem ser usados?

### Conteúdos

1. Regressão linear simples e múltipla, mínimos quadrados, interpretação de coeficientes, variáveis categóricas, categoria de referência, controle estatístico e interações.
2. Diagnóstico de regressão com resíduos, alavancagem, qualidade do ajuste e sensibilidade a casos atípicos. Associação condicionada e limites causais em dados observacionais.
3. Probabilidade, chance e logito. Regressão logística como classificador binário e escolha da regra de decisão.
4. Definição de categorias, operacionalização, guia de anotação, concordância e adjudicação.
5. Separação entre treino, validação e teste para respostas numéricas e categóricas. Validação cruzada no conjunto de desenvolvimento, estratificação, divisão por grupo ou período e prevenção de vazamento.
6. Linhas de base para as duas tarefas. Comparação de modelos com o mesmo conjunto reservado.
7. Avaliação de regressão com erro assinado, MAE, RMSE e inspeção de casos superestimados e subestimados.
8. Avaliação de classificação com matriz de confusão, acurácia, precisão, revocação, F1, calibração, desbalanceamento e custo de erros.
9. Árvores de decisão, classificação textual com TF-IDF e introdução a embeddings.
10. Análise qualitativa dos erros e auditoria por grupo. Explicabilidade global e local, alcance da evidência e decisão de uso.

### Aplicações possíveis

* prever taxas de oferta cultural ou tempo de revisão;
* classificar documentos por tema, gênero, posicionamento ou relevância;
* classificar municípios, instituições ou registros educacionais e auditar falhas entre grupos.

### Produto da unidade

Protótipo de regressão ou classificação, com partições documentadas, linha de base, avaliação no teste, inspeção de casos, explicação do resultado e justificativa de uso ou revisão.

---

## Unidade 9 — Como descobrir grupos e temas sem categorias prévias?

### Problema orientador

Como identificar padrões em uma coleção quando as categorias ainda não estão definidas?

### Conteúdos quantitativos

1. Aprendizado não supervisionado.
2. Padronização.
3. Medidas de distância.
4. K-means.
5. Agrupamento hierárquico.
6. Caracterização dos grupos.
7. Avaliação e estabilidade.

### Conteúdos textuais

1. Agrupamento de documentos.
2. Modelagem de tópicos.
3. Introdução ao LDA.
4. Tópicos baseados em representações vetoriais.
5. Nomeação e interpretação de temas.
6. Evolução de temas ao longo do tempo.

### Questões críticas

1. Um agrupamento computacional corresponde a um grupo social real?
2. Um tópico estatístico equivale a um conceito teórico?
3. Como evitar a reificação das categorias encontradas?

### Produto da unidade

Identificação e interpretação de perfis, agrupamentos ou temas.

---

## Unidade 10 — Como transformar textos em informações estruturadas?

### Problema orientador

Como localizar automaticamente pessoas, instituições, lugares, datas, eventos e relações em documentos?

### Conteúdos

1. Reconhecimento de entidades nomeadas.
2. Regras, dicionários e modelos.
3. Pessoas, organizações, lugares e datas.
4. Desambiguação.
5. Vinculação de entidades.
6. Extração de relações.
7. Extração de eventos.
8. Transformação de texto em tabela.
9. Construção de redes a partir de entidades.
10. Avaliação manual e automática.
11. Necessidade de validação humana.

### Produto da unidade

Base estruturada derivada de documentos textuais.

---

## Unidade 11 — Como analisar mudanças no tempo e no espaço?

### Problema orientador

Como identificar transformações históricas, temporais e territoriais?

### Conteúdos temporais

1. Datas e períodos.
2. Taxas de crescimento.
3. Séries temporais.
4. Tendência.
5. Médias móveis.
6. Comparação entre períodos.
7. Mudanças de definição ao longo do tempo.
8. Temas e palavras ao longo do tempo.

### Conteúdos espaciais

1. Unidades geográficas.
2. Integração entre dados e mapas.
3. Mapas coropléticos.
4. Taxas brutas e padronizadas.
5. Distribuição espacial de indicadores.
6. Distribuição espacial de entidades mencionadas.
7. Falácia ecológica.
8. Problema das unidades geográficas.

### Produto da unidade

Visualização e interpretação de uma transformação temporal ou distribuição territorial.

---

## Unidade 12 — Como utilizar modelos de linguagem de maneira responsável?

### Problema orientador

Em quais tarefas os modelos de linguagem podem auxiliar uma pesquisa e como controlar seus erros?

### Conteúdos

1. Representações vetoriais.
2. Embeddings de palavras e documentos.
3. Noção geral de transformers.
4. Classificação com modelos pré-treinados.
5. Similaridade semântica.
6. Extração de informações.
7. Resumo e perguntas sobre documentos.
8. Prompting.
9. Recuperação aumentada por documentos.
10. Alucinações.
11. Sensibilidade às instruções.
12. Falta de rastreabilidade.
13. Avaliação por amostragem.
14. Comparação com métodos mais simples.
15. Privacidade e envio de dados a serviços externos.

### Produto da unidade

Experimento controlado comparando um modelo de linguagem com uma abordagem de referência.

---

## Unidade 13 — Como saber se os resultados são válidos?

### Problema orientador

Como avaliar se os resultados são tecnicamente corretos e humanisticamente defensáveis?

### Conteúdos

1. Validade de construto.
2. Validade interna e externa.
3. Avaliação quantitativa e qualitativa.
4. Comparação com linhas de base.
5. Inspeção manual de erros.
6. Robustez a escolhas metodológicas.
7. Generalização.
8. Incerteza.
9. Viés de amostra.
10. Viés de corpus.
11. Viés algorítmico.
12. Mudanças entre períodos e contextos.
13. Resultados negativos e inconclusivos.
14. Limites das conclusões.

### Produto da unidade

Seção de avaliação, limitações e ameaças à validade do projeto.

---

## Unidade 14 — Como documentar e comunicar uma pesquisa computacional?

### Problema orientador

Como tornar uma investigação compreensível, verificável e reutilizável?

### Conteúdos

1. Notebooks computacionais.
2. Código documentado.
3. Dicionário de dados.
4. Registro das etapas.
5. Versionamento.
6. Reprodutibilidade.
7. Visualização responsável.
8. Comunicação da incerteza.
9. Distinção entre associação, explicação, predição e causalidade.
10. Proteção de dados.
11. Anonimização.
12. Direitos autorais.
13. Compartilhamento responsável.
14. Estrutura de relatório acadêmico.

### Produto da unidade

Versão reprodutível do projeto e preparação da apresentação final.

---

# 6. Cronograma sugerido

| Semana | Problema central                                                    | Conteúdo principal                               |
| -----: | ------------------------------------------------------------------- | ------------------------------------------------ |
|      1 | Como transformar uma questão humanística em problema computacional? | Pergunta, unidade de análise e operacionalização |
|      2 | Como construir uma base adequada?                                   | Corpus, amostra, variáveis, fontes e metadados   |
|      3 | Como transformar fontes em dados?                                   | Importação, limpeza, OCR, tabelas e textos       |
|      4 | Como conhecer a base?                                               | Estatística descritiva e exploração textual      |
|      5 | Como visualizar e interpretar padrões iniciais?                     | Visualização quantitativa e textual              |
|      6 | Como comparar grupos e documentos?                                  | Comparação estatística e similaridade textual    |
|      7 | Como investigar relações?                                           | Correlação, coocorrência e redes                 |
|      8 | O que queremos prever?                                              | Resposta numérica ou categórica e especificação   |
|      9 | Como ajustar modelos e avaliar seus erros?                          | Regressão, classificação, treino e teste         |
|     10 | Como descobrir grupos e temas?                                      | Agrupamento e modelagem temática                 |
|     11 | Como extrair informações de textos?                                 | Entidades, relações e dados estruturados         |
|     12 | Como analisar mudanças no tempo e no espaço?                        | Séries, mapas e comparação temporal              |
|     13 | Como utilizar modelos de linguagem?                                 | Embeddings, transformers e avaliação             |
|     14 | Como avaliar validade, viés e limitações?                           | Robustez, ética e interpretação                  |
|     15 | Como comunicar uma investigação computacional?                      | Apresentação e avaliação dos projetos            |

---

# 7. Metodologia de ensino

A disciplina será organizada por problemas de pesquisa, combinando:

1. aulas dialogadas;
2. análise de estudos de caso;
3. demonstrações computacionais;
4. laboratórios orientados;
5. leitura crítica de artigos;
6. exercícios de interpretação;
7. desenvolvimento progressivo de projeto;
8. discussão coletiva de resultados e erros.

Cada unidade deve seguir preferencialmente a seguinte sequência:

1. apresentação do problema;
2. discussão do contexto humanístico;
3. definição dos dados necessários;
4. introdução do método;
5. aplicação prática;
6. avaliação dos resultados;
7. discussão das limitações;
8. incorporação da etapa ao projeto.

---

# 8. Projeto integrador

O projeto deverá responder a uma questão de pesquisa utilizando ao menos **dois tipos de evidência ou abordagem**, por exemplo:

* textos e metadados;
* textos e indicadores numéricos;
* análise estatística e análise de redes;
* análise textual e temporal;
* classificação e interpretação qualitativa;
* dados espaciais e registros documentais.

## Etapas do projeto

### Etapa 1 — Proposta

1. pergunta de pesquisa;
2. justificativa;
3. fontes;
4. unidade de análise;
5. resultados esperados.

### Etapa 2 — Construção da base

1. coleta ou seleção;
2. critérios de inclusão;
3. limpeza;
4. metadados;
5. documentação.

### Etapa 3 — Análise exploratória

1. estatísticas;
2. visualizações;
3. exploração textual;
4. identificação de problemas na base.

### Etapa 4 — Modelagem

Aplicação de pelo menos uma técnica, como:

* comparação estatística;
* regressão;
* classificação;
* agrupamento;
* similaridade textual;
* modelagem temática;
* extração de entidades;
* análise de redes.

### Etapa 5 — Avaliação

1. métricas;
2. inspeção qualitativa;
3. análise de erros;
4. robustez;
5. limitações;
6. possíveis vieses.

### Etapa 6 — Comunicação

1. relatório acadêmico em notebook reprodutível;
2. repositório com dados compartilháveis, código e documentação;
3. apresentação oral;
4. demonstração dos resultados.

---

# 9. Avaliação sugerida

| Atividade                           | Peso |
| ----------------------------------- | ---: |
| Exercícios e laboratórios           |  20% |
| Análise crítica de estudo ou artigo |  15% |
| Proposta e estruturação da base     |  15% |
| Entregas intermediárias do projeto  |  20% |
| Projeto final reprodutível          |  20% |
| Apresentação e defesa do projeto    |  10% |

As entregas intermediárias são versões sucessivas do **mesmo notebook**, e não
relatórios independentes. Consulte o [enunciado do trabalho
incremental](trilha_de_trabalhos/README.md) e os [exemplos
preenchidos](trilha_de_trabalhos/exemplo_de_entrega/README.md).

A avaliação do projeto deve considerar:

1. adequação entre pergunta, dados e método;
2. qualidade da preparação dos dados;
3. correção da análise;
4. interpretação dos resultados;
5. avaliação de erros e limitações;
6. clareza da comunicação;
7. reprodutibilidade;
8. postura ética.

---

# 10. Ferramentas sugeridas

A disciplina pode ser realizada prioritariamente em Python, utilizando notebooks.

## Base computacional

* Jupyter Notebook ou Google Colab;
* Python;
* pandas;
* NumPy;
* matplotlib;
* NetworkX;
* scikit-learn.

## Texto

* expressões regulares;
* NLTK ou spaCy;
* scikit-learn;
* sentence-transformers, em caráter introdutório.

## Redes

* NetworkX;
* Gephi, para exploração visual opcional.

## Dados espaciais

* GeoPandas, em caráter introdutório;
* QGIS, como ferramenta complementar.

O foco não deve estar no domínio completo das bibliotecas, mas na capacidade de escolher e utilizar recursos coerentes com a pergunta de pesquisa.

---

# 11. Executar o material no Google Colab

Cada link abaixo abre o notebook diretamente do GitHub. O link não executa
código automaticamente. Quando o notebook utilizar arquivos da pasta `dados`,
execute primeiro a célula **Preparação do ambiente**: ela clona o repositório
somente se necessário e posiciona a execução na unidade correta.

### Unidade 1

| Notebook | Google Colab |
|---|---|
| 00 — Guia da unidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_01/00_guia_da_unidade.ipynb) |
| 01 — Perguntas e problemas | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_01/01_perguntas_e_problemas_computacionais.ipynb) |
| 02 — Representação e operacionalização | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_01/02_representacao_e_operacionalizacao.ipynb) |
| 03 — Dados, corpus e evidências | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_01/03_dados_corpus_e_evidencias.ipynb) |
| 04 — Oficina do projeto | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_01/04_oficina_projeto_de_pesquisa.ipynb) |

### Unidade 2

| Notebook | Google Colab |
|---|---|
| 00 — Guia da unidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_02/00_guia_da_unidade.ipynb) |
| 01 — Fontes, população e seleção | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_02/01_fontes_populacao_e_selecao.ipynb) |
| 02 — Cobertura, vieses e silêncios | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_02/02_cobertura_vieses_e_silencios.ipynb) |
| 03 — Metadados e proveniência | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_02/03_metadados_identificadores_e_proveniencia.ipynb) |
| 04 — Governança, reuso e documentação | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_02/04_governanca_reuso_e_documentacao_de_bases.ipynb) |
| 05 — Oficina do protocolo | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_02/05_oficina_protocolo_da_base.ipynb) |

### Unidade 3

| Notebook | Google Colab |
|---|---|
| 00 — Guia da unidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_03/00_guia_da_unidade.ipynb) |
| 01 — Formatos, importação e extração | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_03/01_formatos_importacao_e_extracao.ipynb) |
| 02 — Estrutura, limpeza e qualidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_03/02_estrutura_limpeza_e_qualidade.ipynb) |
| 03 — Junções e integração | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_03/03_juncoes_integracao_e_reprodutibilidade.ipynb) |
| 04 — Oficina da base processável | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_03/04_oficina_base_processavel.ipynb) |

### Unidade 4

| Notebook | Google Colab |
|---|---|
| 00 — Guia da unidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_04/00_guia_da_unidade.ipynb) |
| 01 — Exploração quantitativa | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_04/01_exploracao_quantitativa.ipynb) |
| 02 — Exploração textual | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_04/02_exploracao_textual.ipynb) |
| 03 — Visualização exploratória | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_04/03_visualizacao_exploratoria.ipynb) |
| 04 — Oficina do relatório | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_04/04_oficina_relatorio_exploratorio.ipynb) |

### Unidade 5

| Notebook | Google Colab |
|---|---|
| 00 — Guia da unidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_05/00_guia_da_unidade.ipynb) |
| 01 — Estimativas e tamanhos de efeito | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_05/01_estimativas_e_tamanhos_de_efeito.ipynb) |
| 02 — Incerteza e testes de hipótese | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_05/02_incerteza_e_testes_de_hipotese.ipynb) |
| 03 — Representação vetorial de textos | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_05/03_representacao_vetorial_de_textos.ipynb) |
| 04 — Similaridade, documentos e versões | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_05/04_similaridade_documentos_e_versoes.ipynb) |
| 05 — Oficina da análise comparativa | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_05/05_oficina_analise_comparativa.ipynb) |

### Unidade 6

| Notebook | Google Colab |
|---|---|
| 00 — Guia da unidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_06/00_guia_da_unidade.ipynb) |
| 01 — Associação entre variáveis categóricas | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_06/01_associacao_variaveis_categoricas.ipynb) |
| 02 — Correlação entre variáveis numéricas | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_06/02_correlacao_variaveis_numericas.ipynb) |
| 03 — Coocorrência e matrizes relacionais | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_06/03_coocorrencia_e_matrizes_relacionais.ipynb) |
| 04 — Grafos, centralidade e comunidades | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_06/04_grafos_centralidade_e_comunidades.ipynb) |
| 05 — Oficina de associação ou rede | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_06/05_oficina_associacao_ou_rede.ipynb) |

### Unidade 7

**Trilha principal**

| Notebook | Google Colab |
|---|---|
| Guia — o que queremos prever? | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_07/00_guia_da_unidade.ipynb) |
| Resposta numérica | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_07/01_resposta_numerica.ipynb) |
| Resposta categórica | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_07/02_resposta_categorica.ipynb) |
| Oficina de especificação | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_07/03_oficina_especificacao.ipynb) |

**Laboratórios complementares de ajuste, para a etapa da Unidade 8**

| Notebook | Google Colab |
|---|---|
| Regressão linear simples | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_07/01_regressao_linear_simples.ipynb) |
| Modelo múltiplo e categorias | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_07/02_regressao_multipla_e_categorias.ipynb) |
| Interações e diagnóstico | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_07/03_interacoes_residuos_e_qualidade.ipynb) |
| Regressão logística | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_07/04_regressao_logistica.ipynb) |
| Oficina de associação condicionada | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_07/05_oficina_modelo_associativo.ipynb) |

### Unidade 8

| Notebook | Google Colab |
|---|---|
| Guia | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_08/00_guia_da_unidade.ipynb) |
| Regressão linear e diagnóstico | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_08/01_regressao_linear_e_diagnostico.ipynb) |
| Teste municipal de regressão e classificação | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_08/02_avaliacao_municipal.ipynb) |
| Categorias, anotação e concordância | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_08/01_categorias_anotacao_e_concordancia.ipynb) |
| Partição e linha de base para textos | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_08/02_treinamento_teste_e_linha_de_base.ipynb) |
| Modelos e erros de classificação | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_08/03_modelos_metricas_e_erros.ipynb) |
| Classificação textual | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_08/04_classificacao_textual_tfidf_e_embeddings.ipynb) |
| Oficina de modelagem e avaliação | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_08/05_oficina_classificacao.ipynb) |

### Unidade 9

| Notebook | Google Colab |
|---|---|
| 00 — Guia da unidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_09/00_guia_da_unidade.ipynb) |
| 01 — Padronização, distância e K-means | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_09/01_padronizacao_distancia_e_kmeans.ipynb) |
| 02 — Hierarquia, caracterização e estabilidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_09/02_hierarquia_caracterizacao_e_estabilidade.ipynb) |
| 03 — Agrupamento de documentos | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_09/03_agrupamento_de_documentos.ipynb) |
| 04 — Modelagem de tópicos e tempo | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_09/04_modelagem_de_topicos_e_tempo.ipynb) |
| 05 — Oficina de agrupamentos e temas | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_09/05_oficina_agrupamentos_e_temas.ipynb) |

### Unidade 10

| Notebook | Google Colab |
|---|---|
| 00 — Guia | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_10/00_guia_da_unidade.ipynb) |
| 01 — Reconhecimento de entidades | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_10/01_reconhecimento_de_entidades.ipynb) |
| 02 — Desambiguação e vinculação | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_10/02_desambiguacao_e_vinculacao.ipynb) |
| 03 — Relações, eventos e tabelas | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_10/03_relacoes_eventos_e_tabelas.ipynb) |
| 04 — Avaliação, validação e rede | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_10/04_avaliacao_validacao_e_rede.ipynb) |
| 05 — Oficina | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_10/05_oficina_base_derivada_de_textos.ipynb) |

### Unidade 11

| Notebook | Google Colab |
|---|---|
| 00 — Guia | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_11/00_guia_da_unidade.ipynb) |
| 01 — Datas, taxas e séries | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_11/01_datas_taxas_e_series.ipynb) |
| 02 — Tendências, médias móveis e rupturas | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_11/02_tendencias_medias_moveis_e_rupturas.ipynb) |
| 03 — Temas e palavras no tempo | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_11/03_temas_e_palavras_no_tempo.ipynb) |
| 04 — Distribuição espacial e taxas | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_11/04_distribuicao_espacial_e_taxas.ipynb) |
| 05 — Oficina | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_11/05_oficina_tempo_ou_espaco.ipynb) |

### Unidade 12

| Notebook | Google Colab |
|---|---|
| 00 — Guia | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_12/00_guia_da_unidade.ipynb) |
| 01 — Representações e transformers | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_12/01_representacoes_e_transformers.ipynb) |
| 02 — Tarefas, prompting e sensibilidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_12/02_tarefas_prompting_e_sensibilidade.ipynb) |
| 03 — Recuperação aumentada por documentos | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_12/03_recuperacao_aumentada_por_documentos.ipynb) |
| 04 — Avaliação, alucinação e privacidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_12/04_avaliacao_alucinacao_e_privacidade.ipynb) |
| 05 — Oficina | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_12/05_oficina_experimento_controlado.ipynb) |

### Unidade 13

| Notebook | Google Colab |
|---|---|
| 00 — Guia | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_13/00_guia_da_unidade.ipynb) |
| 01 — Validade de construto, interna e externa | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_13/01_validade_de_construto_interna_e_externa.ipynb) |
| 02 — Avaliação quantitativa e qualitativa | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_13/02_avaliacao_quantitativa_e_qualitativa.ipynb) |
| 03 — Robustez, incerteza e sensibilidade | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_13/03_robustez_incerteza_e_sensibilidade.ipynb) |
| 04 — Vieses e mudança de contexto | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_13/04_vieses_e_mudanca_de_contexto.ipynb) |
| 05 — Oficina | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_13/05_oficina_validade_e_limitacoes.ipynb) |

### Unidade 14

| Notebook | Google Colab |
|---|---|
| 00 — Guia | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_14/00_guia_da_unidade.ipynb) |
| 01 — Documentação e versionamento | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_14/01_documentacao_e_versionamento.ipynb) |
| 02 — Execução e verificações | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_14/02_execucao_e_verificacoes.ipynb) |
| 03 — Visualização, incerteza e linguagem | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_14/03_visualizacao_incerteza_e_linguagem.ipynb) |
| 04 — Proteção, direitos e compartilhamento | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_14/04_protecao_direitos_e_compartilhamento.ipynb) |
| 05 — Oficina final | [Abrir no Colab](https://colab.research.google.com/github/lalvim/disciplina_computacao_aplicada_humanidades_digitais/blob/main/unidade_14/05_oficina_projeto_final.ipynb) |

Os notebooks discursivos não possuem célula de clonagem. Nos demais, a célula
operacional é separada dos experimentos e não faz parte da avaliação. O
diretório `/content` é temporário: respostas e alterações desaparecem ao fim da
sessão, a menos que o estudante salve uma cópia no Google Drive ou baixe o
arquivo. Consulte também as [orientações oficiais do Colab](https://research.google.com/colaboratory/faq.html).

---

# 12. Delimitação do escopo

Para que a disciplina seja viável em quatro meses, alguns temas devem ser apresentados apenas de forma introdutória:

1. inferência causal;
2. séries temporais avançadas;
3. estatística espacial avançada;
4. modelos multiníveis;
5. análise de sobrevivência;
6. ajuste fino de transformers;
7. treinamento de modelos de linguagem;
8. processamento avançado de imagens, áudio e vídeo;
9. grafos de conhecimento;
10. aprendizado profundo avançado.

Esses assuntos podem aparecer em seminários, projetos específicos ou disciplinas posteriores.

---

# 13. Síntese da progressão pedagógica

A progressão da disciplina será:

**formular a pergunta → construir os dados → explorar → comparar → relacionar → explicar → classificar ou agrupar → integrar evidências → avaliar → interpretar e comunicar.**

Essa organização permite que estudantes com projetos textuais, históricos, sociais, linguísticos ou baseados em dados públicos compartilhem um núcleo metodológico comum, sem que a disciplina se torne apenas uma introdução superficial a muitas ferramentas.
