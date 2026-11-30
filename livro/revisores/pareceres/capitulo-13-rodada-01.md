# Capítulo 13 · Revisão integral e matriz de cobertura

Revisão editorial interna de 30 de novembro de 2026. O [manuscrito](../../capitulos/13-validade/capitulo.qmd) foi cotejado com o [programa da Unidade 13](../../../notes/contexto_disciplina.md#unidade-13--como-saber-se-os-resultados-são-válidos) e os [seis notebooks](../../../unidade_13/README.md). N00 a N05 indicam os notebooks na ordem da unidade.

## Oito perfis

| Perfil | Evidência e verificação |
|---|---|
| Arquitetura editorial | A questão sobre o período antigo prepara as três perguntas de validade. A linha de base conduz aos erros, os erros à verificação dos casos e as diferenças à sensibilidade e ao transporte. |
| Rigor metodológico | O código distingue F1, acurácia, reamostragem e especificações hipotéticas. A comparação com a regra fixa usa os mesmos casos. A abertura por período e origem torna visível a inversão da ordenação entre as origens. |
| Humanidades Digitais e ética | A base é fictícia e não traz os textos integrais. O capítulo separa conceitos, rótulos e hipóteses sobre cobertura, anotação, grafia e OCR. |
| Didática e autonomia | O leitor pode refazer as 240 predições, voltar aos cinco registros exibidos, interpretar o intervalo e discutir a conclusão em três atividades comentadas. A oficina pede revisão de alegações reais do projeto. |
| Reprodutibilidade | Quatro blocos foram executados com NumPy 2.2.6, pandas 2.3.3 e scikit-learn 1.7.2. Conferiram-se a matriz, o bootstrap, os recortes e a junção de notas por identificador. |
| Edição acadêmica | O capítulo referencia interpretação de medidas, validação contextual de análise textual, reamostragem e fontes de dano no ciclo do aprendizado de máquina. [Messick](https://onlinelibrary.wiley.com/doi/10.1002/j.2333-8504.1994.tb01618.x) · [Grimmer e Stewart](https://doi.org/10.1093/pan/mps028) · [Efron](https://doi.org/10.1214/aos/1176344552) · [Suresh e Guttag](https://dspace.mit.edu/entities/publication/38022fcb-6f13-47a7-a0da-00703079af57). |
| Edição digital e acessibilidade | Os registros comentados têm âncoras de linha e os arquivos da unidade acompanham o HTML. As figuras têm texto alternativo, legenda numerada e remissão. O gráfico de F1 usa rótulos numéricos e uma linha tracejada para o patamar. |
| Cobertura curricular e dos notebooks | A matriz abrange os 14 conteúdos, as atividades e o produto. Foram incorporados os seis esquemas e o resultado gráfico de sensibilidade. |

## Inconsistência nos dados de origem

A junção por identificador revelou divergências em C001, C008 e C180. Somente C121 tem o mesmo tipo de erro nos dois arquivos. Os CSVs originais foram copiados sem alterações. O capítulo expõe os dois registros e descreve o que faltaria para localizar a origem da divergência. A nota de C121 concorda com o tipo de saída, enquanto a hipótese temporal permanece em aberto.

## Matriz de cobertura

| Item do programa e laboratório | Evidência no capítulo | Estado |
|---|---|---|
| 1, N00–N01 | [Validade de construto](../../capitulos/13-validade/capitulo.qmd#tipos-de-validade). Palavra, conceito e regra de anotação. | Coberto |
| 2, N01 | [Matriz de validade](../../capitulos/13-validade/capitulo.qmd#tbl-u13-ameacas). Atribuição, explicações alternativas e alcance em outros acervos. | Coberto |
| 3 e 4, N02 | [Avaliação mista](../../capitulos/13-validade/capitulo.qmd#avaliacao-mista). Regra fixa, comparação nos mesmos 240 casos e matriz de confusão. | Coberto |
| 5, N02 | [Inspeção](../../capitulos/13-validade/capitulo.qmd#inspecao-dos-casos). Junção de notas, recortes de leitura e auditoria de erro com escore alto. | Coberto |
| 6, N03 | [Robustez e incerteza](../../capitulos/13-validade/capitulo.qmd#robustez-e-incerteza). Cinco resultados hipotéticos e mudanças de representação, semente ou casos. | Coberto |
| 7, N03–N04 | [Generalização](../../capitulos/13-validade/capitulo.qmd#vieses-e-transporte). Desempenho por contexto e teste temporal com alvo declarado. | Coberto |
| 8, N03 | [Bootstrap](../../capitulos/13-validade/capitulo.qmd#lst-u13-robustez). Mil reamostragens, percentis, unidade e pressuposto de dependência. | Coberto |
| 9–11, N04 | [Vieses e mecanismos rivais](../../capitulos/13-validade/capitulo.qmd#tbl-u13-vieses). Cobertura, corpus, medição e regra de classificação. | Coberto |
| 12, N04 | [Cruzamento de período e origem](../../capitulos/13-validade/capitulo.qmd#tbl-u13-cruzamento). Unidades, tamanhos e inversão da ordem das origens. | Coberto |
| 13, N03 | [Resultados negativos e inconclusivos](../../capitulos/13-validade/capitulo.qmd#resultados-negativos). Patamar, evidência e condições de nova decisão. | Coberto |
| 14, N00 e N05 | [Limites da conclusão](../../capitulos/13-validade/capitulo.qmd#vieses-e-transporte) e [oficina](../../capitulos/13-validade/capitulo.qmd#oficina-validade). Afirmação revisada e evidência que falta. | Coberto |
| A01–A07 e produto, N00–N05 | [Cadeia da afirmação](../../capitulos/13-validade/capitulo.qmd#validade-robustez), exemplos trabalhados e [oficina](../../capitulos/13-validade/capitulo.qmd#oficina-validade). Priorização de ameaças, sensibilidade, revisão por pares e decisão. | Coberto |

## Inventário visual

| Origem | Figura |
|---|---|
| N00 · cadeia de validade | [13.1](../../capitulos/13-validade/capitulo.qmd#fig-u13-cadeia) |
| N01 · tipos de validade | [13.2](../../capitulos/13-validade/capitulo.qmd#fig-u13-validade) |
| N02 · avaliação mista | [13.3](../../capitulos/13-validade/capitulo.qmd#fig-u13-avaliacao) |
| N03 · decisões analíticas | [13.4](../../capitulos/13-validade/capitulo.qmd#fig-u13-robustez) |
| N03 · F1 por cenário, adaptado | [13.5](../../capitulos/13-validade/capitulo.qmd#fig-u13-sensibilidade) |
| N04 · fontes de viés | [13.6](../../capitulos/13-validade/capitulo.qmd#fig-u13-vieses) |
| N05 · oficina | [13.7](../../capitulos/13-validade/capitulo.qmd#fig-u13-oficina) |

## Decisão

A prova HTML passou por conferência de legendas, remissões e arquivos locais. Em Chromium, a navegação por teclado e os acessos a figuras e dados funcionaram sem rede. A página foi verificada em três larguras e passou pela checagem automatizada com axe. A leitura externa e a sessão manual com leitor de tela permanecem pendentes para o fechamento editorial.
