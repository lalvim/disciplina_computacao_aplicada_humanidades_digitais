# Capítulo 11 · Revisão integral e matriz de cobertura

Revisão editorial interna de 30 de novembro de 2026. O [manuscrito](../../capitulos/11-tempo-espaco/capitulo.qmd) foi cotejado com o [programa da Unidade 11](../../../notes/contexto_disciplina.md#unidade-11--como-analisar-mudanças-no-tempo-e-no-espaço) e os [seis notebooks](../../../unidade_11/README.md), identificados abaixo como N00 a N05.

## Oito perfis

| Perfil | Evidência e verificação |
|---|---|
| Arquitetura editorial | A abertura retoma a separação entre data da ocorrência e data da fonte. Contagem e denominador preparam a ruptura administrativa, que prepara a discussão de cobertura lexical e unidades territoriais. |
| Rigor metodológico | A taxa de crescimento usa a taxa recalculada antes do arredondamento. As médias centradas distinguem bordas e ruptura. A padronização aplica pesos comuns por faixa. A junção verifica códigos únicos, cobertura e igualdade dos totais. |
| Humanidades Digitais e ética | As bases e a grade são fictícias. A interpretação lexical distingue mudança histórica, alteração de acervo e qualidade da transcrição. O lugar no mapa é ligado ao papel registrado no documento. |
| Didática e autonomia | Três exemplos permitem conferir a interpretação com números. O salto no cadastro, o ano sem menção com média positiva e a mudança na ordenação de T01 e T10 voltam às tabelas de apoio. |
| Reprodutibilidade | Os quatro blocos foram executados com Python, pandas 2.3.3 e os CSVs distribuídos. Quatro saídas gráficas foram reproduzidas com Matplotlib 3.10.9. |
| Edição acadêmica | Foram cotejados o uso descritivo das médias móveis, a padronização com pesos de uma população de referência e o efeito da agregação geográfica. [Hyndman e Athanasopoulos](https://otexts.com/fpp3/decomposition.html#sec-moving-averages) · [NCHS](https://www.cdc.gov/nchs/hus/sources-definitions/age-adjustment.htm) · [Openshaw](https://www.uio.no/studier/emner/sv/iss/SGO9010/openshaw1983.pdf) · [Robinson](https://fisher.stats.uwo.ca/faculty/aim/2015/9938/articles/Robinson1950AmericanSociologicalReview.pdf). |
| Edição digital e acessibilidade | As figuras têm texto alternativo e remissão. Os mapas incluem códigos territoriais, os dois painéis de taxa compartilham escala e os valores aparecem em tabela. As séries sobrepostas também se distinguem por traço ou espessura. |
| Cobertura curricular e dos notebooks | A matriz cobre oito conteúdos temporais, oito espaciais e o produto. Foram incorporados os seis diagramas e os quatro resultados gráficos dos notebooks. |

## Matriz de cobertura

T e E indicam, respectivamente, os conteúdos temporais e espaciais enumerados no programa.

| Origem | Evidência no capítulo | Estado |
|---|---|---|
| T1 e T3, N00–N01 | [Datas, períodos e série](../../capitulos/11-tempo-espaco/capitulo.qmd#tempo-espaco-taxas). Data da publicação e da ocorrência, unidade anual, frequência e lacunas. | Coberto |
| T2, N01 e A02 | [Série cultural](../../capitulos/11-tempo-espaco/capitulo.qmd#serie-cultural). Contagem, taxa bruta e crescimento da contagem, população e taxa. | Coberto |
| T4 e T5, N02 e A03 | [Tendência e janelas](../../capitulos/11-tempo-espaco/capitulo.qmd#tendencia-e-ruptura). Médias centradas de três, cinco e nove anos, tratamento das bordas e diferença entre leitura retrospectiva e uso preditivo. | Coberto |
| T6 e T7, N02 e A03 | [Comparação por períodos](../../capitulos/11-tempo-espaco/capitulo.qmd#tbl-u11-periodos). Média e mediana, mudança de regra em 1990, comparação de janelas e busca de definição comum. | Coberto |
| T8, N03 e A04 | [Tempo textual](../../capitulos/11-tempo-espaco/capitulo.qmd#tempo-textual). Denominador por documento, distinção entre contagem de menções e proporção de documentos, janela e recorte do corpus. | Coberto |
| E1–E3, N04 | [Unidades, junção e coroplético](../../capitulos/11-tempo-espaco/capitulo.qmd#mapas-e-unidades). Grade, código, geometria, versão, duplicidades e ausências. | Coberto |
| E4–E5, N04 e A05 | [Padronização direta](../../capitulos/11-tempo-espaco/capitulo.qmd#padronizacao-direta). Duas faixas, pesos comuns, inversão de ordenação e mapas com escala comparável. | Coberto |
| E6 | [Entidades no mapa](../../capitulos/11-tempo-espaco/capitulo.qmd#entidades-no-mapa). Retorno a D008, destino, referência nominal, vinculação e cobertura. | Coberto |
| E7–E8, N04 | [Escala territorial](../../capitulos/11-tempo-espaco/capitulo.qmd#escala-territorial). Instabilidade em células pequenas, dois zoneamentos e distinção entre agregados e indivíduos. | Coberto |
| Produto, A01 e A06–A07, N00 e N05 | [Abertura](../../capitulos/11-tempo-espaco/capitulo.qmd#tempo-espaco-taxas) e [oficina](../../capitulos/11-tempo-espaco/capitulo.qmd#oficina-tempo-espaco). Indicador documentado, comparação alternativa, visualização, inspeção e revisão por pares. | Coberto |

## Inventário visual

| Origem | Figura |
|---|---|
| N00 · percurso | [11.1](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-percurso) |
| N01 · denominador | [11.2](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-taxas) |
| N01 · séries de contagem e taxa | [11.3](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-serie) |
| N02 · janelas | [11.4](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-janelas) |
| N02 · tendência e ruptura | [11.5](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-tendencia) |
| N03 · comparação lexical | [11.6](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-lexico) |
| N03 · séries de termos | [11.7](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-termos) |
| N04 · mapa e unidade | [11.8](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-mapa) |
| N04 · três mapas | [11.9](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-mapas) |
| N05 · oficina | [11.10](../../capitulos/11-tempo-espaco/capitulo.qmd#fig-u11-oficina) |

## Decisão

Redação integral e prova HTML preparadas para leitura-piloto. Foram conferidas dez figuras, sete tabelas, quatro listagens, remissões e arquivos distribuídos. Em Chromium, foram testados navegação por teclado, recursos locais sem rede e refluência em 390, 640 e 1.280 pixels. O axe concluiu a avaliação automatizada do conteúdo principal sem apontar violações. A leitura externa e a sessão manual com leitor de tela permanecem pendentes para o fechamento editorial.
