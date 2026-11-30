# Capítulo 10 · Revisão integral e matriz de cobertura

Revisão editorial interna de 30 de novembro de 2026. O [manuscrito](../../capitulos/10-extracao/capitulo.qmd) foi cotejado com o [programa da Unidade 10](../../../notes/contexto_disciplina.md#unidade-10--como-transformar-textos-em-informações-estruturadas) e os [seis notebooks](../../../unidade_10/README.md), identificados abaixo como N00 a N05.

## Oito perfis

| Perfil | Evidência e verificação |
|---|---|
| Arquitetura editorial | O caso de Santa Rita encadeia menção, identidade, alegação, métricas e erro na rede. O Capítulo 9 prepara o retorno aos excertos e a conclusão prepara a agregação de datas e lugares do Capítulo 11. |
| Rigor metodológico | A comparação separa localizar uma forma de acertar tipo e identificador. Os 12 acertos de forma caem para 11 na linha de base que exige os demais campos. A correção contextual é uma auditoria na mesma amostra. |
| Humanidades Digitais e ética | A base se identifica como fictícia. A análise distingue data do documento e da ocorrência, enunciado de validação histórica e vínculo aceito de abstenção documentada. |
| Didática e autonomia | As 12 frases estão no capítulo. Os exemplos D001, D008 e D009 permitem reconstruir posição, decisão de vínculo e distinção entre papéis. As atividades usam a mesma evidência. |
| Reprodutibilidade | Os quatro blocos foram executados com Python e pandas a partir dos CSVs distribuídos. Foram reconstruídos os intervalos das 38 menções e das quatro propostas verificadas e reproduzidos os dois CSVs derivados. |
| Edição acadêmica | O critério de correspondência por posição foi cotejado com a referência de reconhecimento de entidades. A discussão de língua, OCR e contexto histórico foi cotejada com a tarefa HIPE. [Jurafsky e Martin](https://www.web.stanford.edu/~jurafsky/slp3/10.pdf#page=18) · [Ehrmann e colaboradores](https://pmc.ncbi.nlm.nih.gov/articles/PMC7148064/). |
| Edição digital e acessibilidade | Os documentos têm âncoras de linha e os dados e resultados derivados acompanham o HTML. As figuras têm descrição alternativa e a rede indica direção, tipo e documento por aresta. |
| Cobertura curricular e dos notebooks | A matriz cobre os 11 itens e o produto. O inventário incorpora os seis diagramas e a representação gráfica da tabela de arestas. |

## Matriz de cobertura

| Item do programa e laboratório | Evidência no capítulo | Estado |
|---|---|---|
| 1, N01 | [Reconhecimento de menções](../../capitulos/10-extracao/capitulo.qmd#reconhecimento-de-entidades). Tipo, extensão e intervalo verificável. | Coberto |
| 2, N01 | [Regras, dicionários e modelos](../../capitulos/10-extracao/capitulo.qmd#reconhecimento-de-entidades). Padrões, cobertura de variantes e efeito de língua, gênero e OCR. | Coberto |
| 3, N01 | [Tipos](../../capitulos/10-extracao/capitulo.qmd#tbl-u10-mencoes). Pessoa, organização, lugar e data em D001. | Coberto |
| 4, N02 | [Desambiguação](../../capitulos/10-extracao/capitulo.qmd#vinculacao-e-desambiguacao). Santa Rita como lugar ou embarcação. | Coberto |
| 5, N02 | [Vinculação](../../capitulos/10-extracao/capitulo.qmd#tbl-u10-vinculos). Normalização, candidatos, variantes, decisão e abstenção. | Coberto |
| 6, N03 | [Relações](../../capitulos/10-extracao/capitulo.qmd#relacoes-eventos). Direção, vínculo durável, origem, destino e assunto documental. | Coberto |
| 7, N03 | [Eventos e papéis](../../capitulos/10-extracao/capitulo.qmd#tabela-de-evidencias) e [estatuto da alegação](../../capitulos/10-extracao/capitulo.qmd#alegacao-e-negacao). Quatro regras e exemplo de negação. | Coberto |
| 8, N03 e N05 | [Tabela de evidências](../../capitulos/10-extracao/capitulo.qmd#tabela-de-evidencias). Fonte, ano, data explícita, posição e trecho. | Coberto |
| 9, N04 | [Rede derivada](../../capitulos/10-extracao/capitulo.qmd#rede-derivada). Nós pelo catálogo, peso por registro e quatro arestas com fonte. | Coberto |
| 10, N04 | [Avaliação](../../capitulos/10-extracao/capitulo.qmd#avaliacao-da-extracao). Precisão, revocação, F1 e retorno ao falso positivo e ao falso negativo. | Coberto |
| 11, N04 e N05 | [Validação e revisão](../../capitulos/10-extracao/capitulo.qmd#avaliacao-da-extracao) e [oficina](../../capitulos/10-extracao/capitulo.qmd#oficina-extracao). Guia, amostra, adjudicação e inspeção de casos sem proposta. | Coberto |
| A01–A07 e produto, N00–N05 | [Abertura](../../capitulos/10-extracao/capitulo.qmd#extracao-vinculacao), exemplos de extração e [oficina](../../capitulos/10-extracao/capitulo.qmd#oficina-extracao). Atividades adaptadas para construir e auditar uma base derivada. | Coberto |

## Inventário visual

| Origem | Figura |
|---|---|
| N00 · percurso | [10.1](../../capitulos/10-extracao/capitulo.qmd#fig-u10-percurso) |
| N01 · métodos de reconhecimento | [10.2](../../capitulos/10-extracao/capitulo.qmd#fig-u10-metodos) |
| N02 · formas e vínculos | [10.3](../../capitulos/10-extracao/capitulo.qmd#fig-u10-vinculacao) |
| N03 · papéis e evidência | [10.4](../../capitulos/10-extracao/capitulo.qmd#fig-u10-evento) |
| N04 · avaliação | [10.5](../../capitulos/10-extracao/capitulo.qmd#fig-u10-avaliacao) |
| N04 · arestas ilustrativas | [10.6](../../capitulos/10-extracao/capitulo.qmd#fig-u10-rede), desenhada a partir dos quatro eventos verificados |
| N05 · oficina | [10.7](../../capitulos/10-extracao/capitulo.qmd#fig-u10-oficina) |

## Decisão

Redação integral e prova HTML preparadas para leitura-piloto. A conferência automatizada verificou sete figuras, sete tabelas, quatro listagens, remissões, transcrições e arquivos. Em Chromium, a navegação por teclado, a refluência em 390, 640 e 1.280 pixels e a leitura dos recursos locais foram testadas com rede bloqueada. O axe concluiu as verificações automatizadas do conteúdo principal sem apontar violações. A leitura externa e a sessão manual com leitor de tela permanecem pendentes para o fechamento editorial.
