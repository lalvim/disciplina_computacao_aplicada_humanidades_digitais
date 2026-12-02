# Capítulo 9 · Revisão integral e matriz de cobertura

Revisão editorial interna de 30 de novembro de 2026. O [manuscrito](../../capitulos/09-agrupamentos/capitulo.qmd) foi cotejado com o [programa da Unidade 9](../../../notes/contexto_disciplina.md#unidade-9--como-descobrir-grupos-e-temas-sem-categorias-prévias) e os [seis notebooks](../../../unidade_09/README.md). As siglas N00 a N05 identificam os notebooks na ordem da unidade.

## Oito perfis

| Perfil | Evidência e verificação |
|---|---|
| Arquitetura editorial | A passagem da classificação à busca por categorias prepara a escolha da distância. A distância leva ao agrupamento, o agrupamento à leitura dos casos e os textos mistos à modelagem de tópicos. |
| Rigor metodológico | A escala muda a vizinhança de I001. A silhueta e a inércia foram calculadas em cinco valores de k. O ARI compara os mesmos casos e ignora a permutação de rótulos. A estabilidade de cada cenário foi comparada com sua própria partição de referência. |
| Humanidades Digitais e ética | A caracterização distingue características registradas e categorias sociais. O excerto T099 mostra como palavras e leitura documental podem desafiar o nome proposto. A série de tópicos foi interpretada como composição dos excertos simulados. |
| Didática e autonomia | As duas bases foram apresentadas com unidade, campos, recorte, exemplos e limites. Atividades comentadas retomam a mudança de escala, os casos mistos e os efeitos da cobertura na leitura temporal. |
| Reprodutibilidade | Quatro blocos foram executados com os CSVs distribuídos, NumPy 2.2.6, pandas 2.3.3, SciPy 1.15.3 e scikit-learn 1.7.2. Resultados e gráficos foram conferidos. |
| Edição acadêmica | Foram consultadas as fontes primárias sobre silhueta, LDA e agrupamento de representações vetoriais. Os resultados do manuscrito provêm da simulação e a interpretação dos tópicos volta aos excertos. [Rousseeuw](https://wis.kuleuven.be/statdatascience/robust/papers/publications-1987/rousseeuw-silhouettes-jcam-sciencedirectopenarchiv.pdf) · [Blei, Ng e Jordan](https://www.jmlr.org/papers/v3/blei03a.html) · [Grootendorst](https://arxiv.org/abs/2203.05794). |
| Edição digital e acessibilidade | Figuras e tabelas têm remissão e legenda numeradas, e as ilustrações incluem texto alternativo. A série temporal distingue os tópicos também por traços e marcadores. Os dados completos acompanham a edição. |
| Cobertura curricular e dos notebooks | A matriz localiza os sete conteúdos quantitativos, os seis textuais, as três questões críticas e o produto. O inventário inclui as seis figuras estáticas e os três resultados gráficos dos notebooks. |

## Matriz de cobertura

| Origem | Evidência no capítulo | Estado |
|---|---|---|
| Q1, N00 | [Categorias em aberto](../../capitulos/09-agrupamentos/capitulo.qmd#agrupamentos-topicos). Diferença entre categoria-alvo, grupo e tópico. | Coberto |
| Q2–Q3, N01 | [Padronização e distância](../../capitulos/09-agrupamentos/capitulo.qmd#padronizacao-e-distancia). Distância euclidiana trabalhada nas duas escalas, Manhattan e cosseno. | Coberto |
| Q4, N01, A02 | [K-means e silhueta](../../capitulos/09-agrupamentos/capitulo.qmd#kmeans-e-silhueta). Atualização de centros, sementes, inércia e cinco valores de k. | Coberto |
| Q5–Q6, N02 | [Hierarquia e perfis](../../capitulos/09-agrupamentos/capitulo.qmd#hierarquia-e-perfis). Regra de Ward, alturas do dendrograma, corte, medianas e comparação dos casos. | Coberto |
| Q7, N02, A03 | [Estabilidade](../../capitulos/09-agrupamentos/capitulo.qmd#estabilidade). ARI entre métodos e em 20 subamostras, com e sem sobreposição simulada. | Coberto |
| T1, N03, A04 | [Agrupamento textual](../../capitulos/09-agrupamentos/capitulo.qmd#agrupamento-textual). TF-IDF, centros, silhueta cosseno, margem, releitura e contagens por período. | Coberto |
| T2–T3, N04 | [Modelagem de tópicos](../../capitulos/09-agrupamentos/capitulo.qmd#modelagem-de-topicos). Contagens, distribuições de palavras, pesos por documento, configuração e dois ajustes alternativos. | Coberto |
| T4 | [Tópicos vetoriais](../../capitulos/09-agrupamentos/capitulo.qmd#topicos-vetoriais). Embeddings, agrupamento, termos distintivos e critérios de comparação. | Coberto |
| T5, N03–N04 | [Nomeação e evidência](../../capitulos/09-agrupamentos/capitulo.qmd#interpretacao-dos-topicos). Termos, dois casos contrastantes e nomes provisórios. | Coberto |
| T6, N04, A05 | [Composição temporal](../../capitulos/09-agrupamentos/capitulo.qmd#topicos-ao-longo-do-tempo). Mesmo modelo para todos os períodos, média por excerto, denominador e possíveis mudanças de cobertura. | Coberto |
| Críticas 1–3, N00, N02 e N04 | [Perfis](../../capitulos/09-agrupamentos/capitulo.qmd#hierarquia-e-perfis), [interpretação de tópicos](../../capitulos/09-agrupamentos/capitulo.qmd#interpretacao-dos-topicos) e [oficina](../../capitulos/09-agrupamentos/capitulo.qmd#oficina-agrupamentos). Distinção entre partição, grupo social, padrão lexical e conceito teórico. | Coberto |
| A01, A06–A07, N00 e N05 | [Abertura](../../capitulos/09-agrupamentos/capitulo.qmd#agrupamentos-topicos) e [oficina](../../capitulos/09-agrupamentos/capitulo.qmd#oficina-agrupamentos). Hipótese provisória, duas soluções, inspeção dos casos, decisão e revisão por pares. | Coberto |

## Inventário visual

| Origem | Figura |
|---|---|
| N00 · percurso | [9.1](../../capitulos/09-agrupamentos/capitulo.qmd#fig-u09-percurso) |
| N01 · escala | [9.2](../../capitulos/09-agrupamentos/capitulo.qmd#fig-u09-escala) |
| N01 · curvas de inércia e silhueta | [9.3](../../capitulos/09-agrupamentos/capitulo.qmd#fig-u09-k) |
| N02 · fusões e corte | [9.4](../../capitulos/09-agrupamentos/capitulo.qmd#fig-u09-hierarquia) |
| N02 · dendrograma | [9.5](../../capitulos/09-agrupamentos/capitulo.qmd#fig-u09-dendrograma) |
| N03 · vetorização e releitura | [9.6](../../capitulos/09-agrupamentos/capitulo.qmd#fig-u09-vetores) |
| N04 · mistura de tópicos | [9.7](../../capitulos/09-agrupamentos/capitulo.qmd#fig-u09-lda) |
| N04 · curva temporal adaptada | [9.8](../../capitulos/09-agrupamentos/capitulo.qmd#fig-u09-tempo) |
| N05 · evidência e interpretação | [9.9](../../capitulos/09-agrupamentos/capitulo.qmd#fig-u09-oficina) |

## Decisão

Redação integral e prova HTML preparadas para leitura-piloto. Foram conferidos nove figuras, 14 tabelas, quatro códigos, os registros citados e os arquivos distribuídos. O Chromium abriu imagens e fórmulas em MathML sem rede, com navegação por teclado e refluência a 390, 640 e 1.280 pixels. O axe concluiu a auditoria automatizada do conteúdo principal sem apontar violações. A leitura externa e a sessão manual com leitor de tela permanecem pendentes para o fechamento editorial.

## Rodada complementar de hierarquia textual

A [hierarquia com embeddings](../../capitulos/09-agrupamentos/capitulo.qmd#hierarquia-textual-embeddings) reúne o ajuste de Ward, os termos distintivos por c-TF-IDF e a composição de cada grupo. Os perfis remetem a excertos típicos e de fronteira. O LDA é ajustado na coleção inteira, e as médias por grupo preservam a comparabilidade dos tópicos. A leitura diferencia os agrupamentos da mistura de tópicos e considera as repetições do corpus simulado.

## Rodada complementar de dissimilaridade e projeção

O [Capítulo 5](../../capitulos/05-comparacao/capitulo.qmd#matriz-dissimilaridade) abre a matriz de dissimilaridade entre quatro documentos. O [Capítulo 9](../../capitulos/09-agrupamentos/capitulo.qmd#tsne-vizinhancas) usa as mesmas unidades e os mesmos embeddings na comparação entre PCA e duas perplexidades do t-SNE. A leitura de T009 distingue a preservação de vizinhos locais das distâncias entre grupos na figura. As duas práticas e suas saídas estão nos respectivos notebooks.
