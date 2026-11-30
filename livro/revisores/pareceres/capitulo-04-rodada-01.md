# Capítulo 4 · Revisão integral e matriz de cobertura

Rodada editorial interna de 29 de novembro de 2026. A ementa e os materiais da unidade foram conferidos na versão `9ef4ed2`. O [capítulo](../../capitulos/04-exploracao/capitulo.qmd) trabalha com a mesma base de 24 fichas usada nos notebooks. O perfil quantitativo usa as extensões atribuídas às fichas. O perfil lexical usa os trechos fornecidos no campo de texto.

- N00 · [Guia e diagnóstico](../../../unidade_04/00_guia_da_unidade.ipynb)
- N01 · [Exploração quantitativa](../../../unidade_04/01_exploracao_quantitativa.ipynb)
- N02 · [Exploração textual](../../../unidade_04/02_exploracao_textual.ipynb)
- N03 · [Visualização exploratória](../../../unidade_04/03_visualizacao_exploratoria.ipynb)
- N04 · [Oficina do relatório exploratório](../../../unidade_04/04_oficina_relatorio_exploratorio.ipynb)

## Oito perfis

| Perfil | Evidência e ajuste conferido |
|---|---|
| Arquitetura editorial e voz | Os dois valores de 1900 motivam a inspeção do corpus. Gênero e tema levam da tabela cruzada aos tokens. Frequências levam a contextos, a pares e à comparação de vocabulário. A série recupera a pergunta de abertura e a oficina exige voltar aos três documentos. A transição final prepara medida de diferença e incerteza do Capítulo 5. |
| Rigor metodológico | A frase “a extensão em 1900 se destaca” tem unidade, recorte e denominador. Retirar D023 em uma cópia muda o resumo desse ano de 1.445 com duas fichas para 790 com uma. A média da base completa é 701,58 e a mediana, 621,50. O histograma usa área proporcional à contagem, com alturas de 4 e 0,25 para intervalos de larguras 200 e 1.200. |
| Humanidades Digitais e fontes | D011 e D023 exibem o mesmo trecho com extensões atribuídas diferentes. A leitura próxima impede inferir contagem integral do trecho. D001 tem tema atribuído educação e vocabulário de trabalho, o que evidencia a diferença entre classificação e conteúdo. A proveniência documenta que o extremo foi construído para o exercício. |
| Didática e autonomia | Quem abre o capítulo consegue identificar unidade, campos, origem, limites, parâmetros e dados de apoio antes de usar os exemplos. O percurso inclui previsões, cálculos trabalhados, leitura em contexto e oficina com exemplos de interpretação, hipóteses alternativas e devolutiva entre pares. |
| Reprodutibilidade | Os nove blocos foram executados com Python 3.10.12, pandas 2.3.3 e Matplotlib 3.10.9, a partir de uma cópia dos dados do HTML. As saídas foram conferidas com as tabelas. Sete SVGs e o CSV de diversidade foram reconstruídos. A variante com tema ausente usou 23 fichas no denominador. Os gráficos foram reexecutados em uma cópia sem D023. |
| Edição acadêmica e referências | Conferiram-se a distinção de escalas, a apresentação de marginais na medida de PMI e a atribuição das escolhas gráficas. As fontes de apoio ficam junto dos conceitos correspondentes. As fórmulas receberam explicação em prosa e usam MathML no HTML para leitura offline. |
| Edição digital e acessibilidade | Conferiram-se 16 figuras com descrição alternativa, 12 tabelas e nove blocos. As legendas e referências cruzadas foram verificadas no Quarto 1.11.9. Na adaptação dos gráficos, os painéis de TTR compartilham a escala, histograma e boxplot compartilham o eixo horizontal e a legenda de dispersão mostra símbolos além da cor. |
| Cobertura curricular e visual | A matriz localiza sete itens quantitativos, oito textuais e seis de visualização da ementa, além do produto e das seis atividades. Os 16 recursos visuais correspondem aos nove arquivos ilustrativos e aos sete gráficos calculados dos notebooks. |

## Matriz de cobertura

Q, T e V indicam os números dos tópicos quantitativos, textuais e de visualização no [programa da Unidade 4](../../../notes/contexto_disciplina.md#unidade-4--como-conhecer-uma-base-antes-de-aplicar-modelos).

| Origem | Conteúdo e evidência no livro | Estado |
|---|---|---|
| Q1, N01 Tipos | [Tipo de variável](../../capitulos/04-exploracao/capitulo.qmd#perfil-quantitativo). Escalas nominal, ordinal, intervalar e razão, tempo, horários cíclicos, discreto e contínuo e diferença entre medida e identificador. | Coberto |
| Q2, N01 Frequências | [Frequências](../../capitulos/04-exploracao/capitulo.qmd#frequencias-categoricas). Contagem, proporção, indicador, denominador e ausência. | Coberto |
| Q3, N01 Centro | [Centro](../../capitulos/04-exploracao/capitulo.qmd#distribuicao-exploracao). Média, mediana par e ímpar, moda, empates e efeito do extremo. | Coberto |
| Q4, N01 Dispersão | [Dispersão](../../capitulos/04-exploracao/capitulo.qmd#distribuicao-exploracao). Amplitude, quartis lineares, IQR, variância, desvio-padrão e denominadores. | Coberto |
| Q5–Q6, N01 Distribuição | [Distribuição e extremos](../../capitulos/04-exploracao/capitulo.qmd#distribuicao-exploracao). Regra de 1,5 IQR, D023, proveniência e comparação com e sem o caso. | Coberto |
| Q7, N01 Contingência | [Gênero e tema](../../capitulos/04-exploracao/capitulo.qmd#tabela-contingencia). Contagens conjuntas e proporções por linha e seus denominadores. | Coberto |
| T1–T2, N02 Segmentação | [Tokenização](../../capitulos/04-exploracao/capitulo.qmd#tokenizacao-e-frequencias). Minúsculas, acentos, pontuação, limites dos documentos e filtro funcional. | Coberto |
| T3–T4, N02 Frequências | [Denominadores textuais](../../capitulos/04-exploracao/capitulo.qmd#tokenizacao-e-frequencias). 24 ocorrências de “trabalho”, 936 tokens originais e 600 após filtro. | Coberto |
| T5, N02 Concordâncias | [Concordância](../../capitulos/04-exploracao/capitulo.qmd#concordancias). Janela de quatro tokens, preservação do ID e das palavras funcionais, fronteira documental e repetições dentro de uma ficha. | Coberto |
| T6–T7, N02 N-gramas | [Colocações](../../capitulos/04-exploracao/capitulo.qmd#bigramas-e-pmi). Pares adjacentes, PMI com marginais por posição, corte de frequência e retorno às concordâncias. | Coberto |
| T8, N02 Diversidade | [TTR](../../capitulos/04-exploracao/capitulo.qmd#diversidade-lexical). Formas e tokens, comparação bruta e em 19 tokens, limite do início do trecho e arquivo de apoio. | Coberto |
| V1, N03 Categorias | [Barras](../../capitulos/04-exploracao/capitulo.qmd#barras-histograma-boxplot). Categorias separadas, origem em zero e tabela equivalente. | Coberto |
| V2–V3, N03 Distribuições | [Histograma e boxplot](../../capitulos/04-exploracao/capitulo.qmd#barras-histograma-boxplot). Larguras, alturas, áreas, quartis, bigodes e ponto isolado. | Coberto |
| V4–V5, N03 Pares e tempo | [Dispersão e série](../../capitulos/04-exploracao/capitulo.qmd#dispersao-e-tempo). Pontos por documento, símbolos de gênero, média anual, duas observações por ano e limite de tendência histórica. | Coberto |
| V6, N03 Termos | [Barras textuais](../../capitulos/04-exploracao/capitulo.qmd#visualizacao-de-termos). Escala comparável, empates e relação entre regra, tabela e figura. | Coberto |
| N00 A01, N01 A02, N02 A03, N03 A04 | [Diagnóstico](../../capitulos/04-exploracao/capitulo.qmd#corpus-exploracao) e [entrega](../../capitulos/04-exploracao/capitulo.qmd#entrega-relatorio). Perguntas iniciais, perfil de cada modalidade, quatro famílias de evidência e teste por alteração reversível. | Coberto |
| Produto, N04 A05–A06 | [Oficina](../../capitulos/04-exploracao/capitulo.qmd#relatorio-exploratorio). Três casos, até três hipóteses, alternativas, dados necessários, limites, rubrica de 14 pontos e revisão por pares. | Coberto |

## Inventário visual

| Origem | Figura | Correspondência no livro |
|---|---|---|
| N00 | [4.1](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-abertura) | Ilustração de abertura. |
| N00 | [4.2](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-percurso) | Percurso e retorno. |
| N01 | [4.3](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-tipos) | Tipos de variável. |
| N01, saída calculada | [4.4](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-centro) | Média, mediana e extremo. |
| N02 | [4.5](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-tokenizacao) | Fluxo de tokenização. |
| N02 | [4.6](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-pmi) | Anatomia da PMI. |
| N02, saída calculada | [4.7](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-ttr) | TTR bruta e padronizada. |
| N03 | [4.8](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-escolha) | Escolha pela pergunta. |
| N03, saída calculada | [4.9](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-barras) | Categorias por tema. |
| N03, saída calculada | [4.10](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-histograma) | Histograma e boxplot. |
| N03, saída calculada | [4.11](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-dispersao) | Dispersão por gênero. |
| N03, saída calculada | [4.12](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-tempo) | Fichas e agregados anuais. |
| N03, saída calculada | [4.13](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-termos) | Frequências textuais. |
| N04 | [4.14](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-cadeia) | Cadeia de evidência. |
| N04 | [4.15](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-ciclo) | Retorno aos casos. |
| N00 | [4.16](../../capitulos/04-exploracao/capitulo.qmd#fig-u04-escrita) | Camadas da escrita exploratória. |

## Decisão

Redação integral e cobertura curricular concluídas. Edição HTML aprovada para leitura-piloto. No Chromium, conferiram-se navegação por teclado, árvore de acessibilidade e leitura das fórmulas MathML com a rede bloqueada. O conteúdo coube nas larguras de 390, 640 e 1.280 pixels. A auditoria com axe não apontou violações nas verificações automatizadas de níveis A e AA aplicadas ao conteúdo principal. A sessão manual com leitor de tela permanece pendente para o fechamento editorial.
