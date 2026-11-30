# Capítulo 6 · Revisão integral e matriz de cobertura

Revisão editorial interna de 30 de novembro de 2026. Programa e notebooks consultados na versão `3832d3f`. O [capítulo](../../capitulos/06-associacao/capitulo.qmd) apresenta separadamente as 80 fichas associativas, os 24 documentos com entidades e os 12 registros de correspondência fictícia.

- N00 · [Guia e diagnóstico](../../../unidade_06/00_guia_da_unidade.ipynb)
- N01 · [Associação categórica](../../../unidade_06/01_associacao_variaveis_categoricas.ipynb)
- N02 · [Correlação](../../../unidade_06/02_correlacao_variaveis_numericas.ipynb)
- N03 · [Coocorrência e matrizes relacionais](../../../unidade_06/03_coocorrencia_e_matrizes_relacionais.ipynb)
- N04 · [Grafos, centralidades e comunidades](../../../unidade_06/04_grafos_centralidade_e_comunidades.ipynb)
- N05 · [Oficina incremental](../../../unidade_06/05_oficina_associacao_ou_rede.ipynb)

## Oito perfis

| Perfil | Evidência e verificação |
|---|---|
| Arquitetura editorial e voz | O exemplo inicial distingue nome compartilhado e remessa de carta. As fichas do primeiro exemplo reaparecem na dispersão e no teste de sensibilidade. A unidade do par reaparece na janela textual e na presença documental. A passagem da projeção à correspondência muda a evidência e a direção. O fechamento liga a variação entre estratos à regressão do Capítulo 7. |
| Rigor metodológico | As proporções usam 40 fichas por período. Qui-quadrado e V descrevem as discrepâncias em relação às margens. A comparação de sensibilidade conserva extensão e circulação como par e altera apenas a inclusão de R013. Pearson e Spearman foram testados com um caso de ausências alternadas para verificar que os postos são obtidos dos pares completos. |
| Humanidades Digitais e crítica das fontes | A coocorrência de Ana F. com o Jornal Horizonte foi ligada a D003. A ficha também produz outros pares. Confrontaram-se os 42 pares, os pesos e as entidades da trilha com as fontes. A diferença entre presença conjunta e evento dirigido é explicada pelo caso de remessas e pelo laço preservado. |
| Didática e autonomia | O texto dá unidades e regras antes das medidas e retoma casos junto às interpretações. O leitor pode refazer as proporções, a janela, os pares de D003 e o grau do Jornal Horizonte. A oficina dá uma conclusão trabalhada e pede uma explicação alternativa, três fontes e uma decisão de continuidade. |
| Reprodutibilidade | Os nove blocos foram executados com Python 3.10.12, pandas 2.3.3, NumPy 2.2.6, NetworkX 3.4.2 e Matplotlib 3.10.9, a partir dos arquivos distribuídos. Foram conferidas as saídas e a geração de três gráficos e dois CSVs. Repetir Ana F. em D003 preservou a incidência e os pesos. A agregação dirigida conservou 24 cartas. |
| Edição acadêmica e referências | A referência de independência e a estatística foram confrontadas com o [NIST](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/chistest.htm). A convenção de caminhos mínimos e o sentido do peso foram conferidos na [documentação do NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.betweenness_centrality.html). O exemplo de personagens remete ao [projeto de Moretti](https://litlab.stanford.edu/projects/network-theory-plot-analysis/). |
| Edição digital e acessibilidade | A edição do Quarto 1.11.9 traz 14 tabelas, nove figuras e nove listagens com legendas e remissões numéricas. Os gráficos calculados têm fontes numéricas e legendas. Forma e cor distinguem os pontos de cada local e os nós de cada comunidade. Foram conferidos os links para arquivos, âncoras e laboratórios. |
| Cobertura curricular e dos notebooks | A matriz cobre os 16 itens do programa, o produto e as sete atividades. Os seis diagramas e os três resultados gráficos dos notebooks constam do inventário. A oficina atualiza o relatório iniciado nas unidades anteriores. |

## Matriz de cobertura

Q e R indicam itens quantitativos e textuais ou relacionais do [programa da Unidade 6](../../../notes/contexto_disciplina.md#unidade-6--como-investigar-relações-entre-características).

| Origem | Conteúdo e evidência no capítulo | Estado |
|---|---|---|
| Q1, N01 §1 | [Tabela de contingência](../../capitulos/06-associacao/capitulo.qmd#contingencia-e-cramer). Contagens, totais e porcentagens dentro de cada período. | Coberto |
| Q2, N01 §2–3 | [Associação categórica](../../capitulos/06-associacao/capitulo.qmd#associacao-categorica). Frequências esperadas, qui-quadrado, V de Cramér e retorno à classificação e às margens. | Coberto |
| Q3–Q5, N02 §1–2 | [Pearson e Spearman](../../capitulos/06-associacao/capitulo.qmd#pearson-e-spearman). Nuvem de pontos, forma linear ou monotônica, empates, pares completos e grupos. | Coberto |
| Q6–Q8, N02 §2 e interpretação | [Sensibilidade e causalidade](../../capitulos/06-associacao/capitulo.qmd#sensibilidade-e-causalidade). Estratos, seleção, extremo, tendência temporal espúria, fator comum, causa reversa e evidência causal. | Coberto |
| R1, N03 §1 | [Janela textual](../../capitulos/06-associacao/capitulo.qmd#janela-textual). Pares sem direção, posição, duas janelas e fronteiras entre textos. | Coberto |
| R2 e R4, N03 §1–2 | [Incidência e projeção](../../capitulos/06-associacao/capitulo.qmd#incidencia-e-projecao). Presença binária, produto matricial, diagonal zerada, pesos e fontes. | Coberto |
| R3, N03 §3, N04 §3 | [Verificação do vínculo](../../capitulos/06-associacao/capitulo.qmd#trilha-documental). Pessoas e instituições numa ficha, papel documental e diferença entre presença e evento de remessa. | Coberto |
| R5–R6, N04 §1–2 | [Grafo](../../capitulos/06-associacao/capitulo.qmd#grafos-e-centralidades). Nós, arestas, pesos, atributos, direção e desenho por forças. | Coberto |
| R7, N04 §2–3 | [Correspondência, citações e personagens](../../capitulos/06-associacao/capitulo.qmd#correspondencia-e-direcao). Agregação por par, direção, cenas, fala, laço e contagens de entrada e saída. | Coberto |
| R8, N04 §2 | [Centralidade e partição](../../capitulos/06-associacao/capitulo.qmd#medidas-e-comunidades) e [limiar](../../capitulos/06-associacao/capitulo.qmd#limiar-e-sensibilidade). Grau, força, intermediação, modularidade, dois limiares e universo constante. | Coberto |
| N00 A01, N01 A02, N02 A03 | [Diagnóstico](../../capitulos/06-associacao/capitulo.qmd#associacao-redes), [auditoria categórica](../../capitulos/06-associacao/capitulo.qmd#conferir-categorias) e [correlação com sensibilidade](../../capitulos/06-associacao/capitulo.qmd#sensibilidade-e-causalidade). Atividade em dupla, alternativa categórica e comparação por local e com extremo. | Coberto |
| N03 A04, N04 A05 | [Trilha documental](../../capitulos/06-associacao/capitulo.qmd#trilha-documental) e [medidas](../../capitulos/06-associacao/capitulo.qmd#medidas-e-comunidades). Recorte da Capital, contraste de entidades, três ou mais fontes e alternativas de limiar. | Coberto |
| Produto, N05 A06–A07 | [Oficina](../../capitulos/06-associacao/capitulo.qmd#oficina-associacao). Associação, grafo ou justificativa de adiamento, código, sensibilidade, arquivos, parecer e pergunta seguinte. | Coberto |

## Inventário visual

| Origem | Figura | Função |
|---|---|---|
| N00 · percurso | [6.1](../../capitulos/06-associacao/capitulo.qmd#fig-u06-percurso) | Liga pergunta, regra e casos. |
| N01 · tabela condicional | [6.2](../../capitulos/06-associacao/capitulo.qmd#fig-u06-condicional) | Distingue contagem, proporção e referência. |
| N01 · saída calculada | [6.3](../../capitulos/06-associacao/capitulo.qmd#fig-u06-barras) | Compara 32,5% e 62,5%. |
| N02 · saída calculada | [6.4](../../capitulos/06-associacao/capitulo.qmd#fig-u06-dispersao) | Mostra os pares e a separação visual por local. |
| N02 · causalidade | [6.5](../../capitulos/06-associacao/capitulo.qmd#fig-u06-causas) | Apresenta explicações rivais. |
| N03 · projeção bipartida | [6.6](../../capitulos/06-associacao/capitulo.qmd#fig-u06-projecao) | Liga presença, projeção e retorno à ficha. |
| N04 · centralidades | [6.7](../../capitulos/06-associacao/capitulo.qmd#fig-u06-centralidades) | Compara três sentidos de posição. |
| N04 · saída calculada | [6.8](../../capitulos/06-associacao/capitulo.qmd#fig-u06-grafo) | Materializa peso, força e comunidade. |
| N05 · cadeia do argumento | [6.9](../../capitulos/06-associacao/capitulo.qmd#fig-u06-oficina) | Vincula oficina, casos e interpretação. |

## Decisão

Redação integral e cobertura curricular concluídas. Edição HTML aprovada para leitura-piloto. No Chromium, conferiram-se navegação por teclado, árvore de acessibilidade, fórmulas MathML com rede bloqueada e refluência em 390, 640 e 1.280 pixels. A auditoria com axe não apontou violações nas verificações automatizadas aplicadas ao conteúdo principal. A sessão manual com leitor de tela permanece pendente para o fechamento editorial.
