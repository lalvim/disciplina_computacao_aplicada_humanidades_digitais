# Capítulo 12 · Revisão integral e matriz de cobertura

Revisão editorial interna de 30 de novembro de 2026. O [manuscrito](../../capitulos/12-modelos-linguagem/capitulo.qmd) foi cotejado com o [programa da Unidade 12](../../../notes/contexto_disciplina.md#unidade-12--como-utilizar-modelos-de-linguagem-de-maneira-responsável) e os [seis notebooks](../../../unidade_12/README.md). N00 a N05 identificam os notebooks na ordem da unidade.

## Oito perfis

| Perfil | Evidência e verificação |
|---|---|
| Arquitetura editorial | A distinção entre dois indicadores prepara a recuperação. A recuperação devolve trechos para formulação e citação. O capítulo segue do acervo à busca, à rubrica e à decisão de uso. |
| Rigor metodológico | O cosseno é tratado como medida de ordenação. A cobertura nos primeiros um e dois candidatos foi conferida em relação ao escopo declarado. A auditoria distingue presença da fonte, correção da citação e adequação da abstenção. |
| Humanidades Digitais e ética | A leitura volta a datas, unidades, negações e contexto. A simulação usa apenas dados fictícios e descreve condições de retenção, minimização e revisão antes de um envio externo. |
| Didática e autonomia | Os dez excertos e as seis respostas hipotéticas aparecem em tabelas. Os casos F002, F006 e F009 conduzem da busca à leitura da evidência. As atividades têm devolutiva e a oficina retoma o projeto. |
| Reprodutibilidade | Quatro blocos foram executados localmente com pandas 2.3.3 e scikit-learn 1.7.2. Foram conferidos o ranking, os trechos, as contagens, a citação contraditória e o retorno da referência local em P02. O código trabalha com respostas simuladas. |
| Edição acadêmica | A projeção SVD foi distinguida de uma representação contextual. Foram cotejados o mecanismo de atenção, o papel do pré-treinamento, a combinação entre recuperação e geração e o perfil de risco. [Vaswani e colaboradores](https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html) · [Devlin e colaboradores](https://aclanthology.org/N19-1423/) · [Lewis e colaboradores](https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html) · [NIST](https://doi.org/10.6028/NIST.AI.600-1). |
| Edição digital e acessibilidade | Os seis diagramas têm texto alternativo e remissões numeradas. Os documentos e as saídas têm âncoras de linha, e os CSVs acompanham o HTML. |
| Cobertura curricular e dos notebooks | A matriz localiza os 15 itens do programa, os laboratórios e o produto. As diferenças do exemplo de busca estão explícitas. O filtro de pontuação positiva deixa de preencher posições com documentos lexicalmente desconectados. |

## Matriz de cobertura

| Origem | Evidência no capítulo | Estado |
|---|---|---|
| 1 e 2, N01 | [Representações](../../capitulos/12-modelos-linguagem/capitulo.qmd#representacoes-e-transformers). TF-IDF esparso, projeção local, embeddings de palavras e documentos. | Coberto |
| 3, N01 | [Atenção](../../capitulos/12-modelos-linguagem/capitulo.qmd#atencao-e-transformers). Tokens, consultas, chaves, valores, contexto e geração. | Coberto |
| 4 e 5, N01 e N02 | [Pré-treinamento e similaridade](../../capitulos/12-modelos-linguagem/capitulo.qmd#atencao-e-transformers). BERT, classificação anotada, comparação semântica, ranking e leitura de vizinhos enganosos. | Coberto |
| 6 e 7, N02 e N03 | [Escolha da tarefa](../../capitulos/12-modelos-linguagem/capitulo.qmd#prompting-e-protocolo) e [extração](../../capitulos/12-modelos-linguagem/capitulo.qmd#tbl-u12-extracao). Classificação, resumo, pergunta sobre fontes e extração de valores com trecho. | Coberto |
| 8 e 11, N02 | [Instrução e protocolo](../../capitulos/12-modelos-linguagem/capitulo.qmd#prompting-e-protocolo). Variantes sobre a mesma amostra, escopo, formato, abstenção e registro. | Coberto |
| 9 e 12, N03 | [Recuperação aumentada](../../capitulos/12-modelos-linguagem/capitulo.qmd#recuperacao-aumentada) e [falhas de rastreabilidade](../../capitulos/12-modelos-linguagem/capitulo.qmd#falhas-na-recuperacao). Recuperação, geração, citação, posições e cobertura. | Coberto |
| 10, N02 e N04 | [Avaliação de modelos](../../capitulos/12-modelos-linguagem/capitulo.qmd#avaliacao-de-modelos). Informação sem apoio, contradição, extrapolação e casos concretos. | Coberto |
| 13, N04 | [Rubrica e abstenção](../../capitulos/12-modelos-linguagem/capitulo.qmd#rubrica-e-abstencao). Amostragem, unidade de avaliação, denominadores e adjudicação. | Coberto |
| 14, N03 e N04 | [Comparação com procedimento simples](../../capitulos/12-modelos-linguagem/capitulo.qmd#linha-de-base-modelos). Busca e extração local, condições de comparação e leitura humana. | Coberto |
| 15, N04 | [Privacidade e decisão](../../capitulos/12-modelos-linguagem/capitulo.qmd#privacidade-e-decisao). Reidentificação, retenção, controle de acesso e condições de uso e revisão. | Coberto |
| Produto, N00–N05, A01–A07 | [Abertura](../../capitulos/12-modelos-linguagem/capitulo.qmd#modelos-recuperacao) e [oficina](../../capitulos/12-modelos-linguagem/capitulo.qmd#oficina-modelos). Protocolo controlado, comparação, casos e decisão de adoção, revisão ou adiamento. | Coberto |

## Inventário visual

| Origem | Figura |
|---|---|
| N00 · percurso de uso | [12.1](../../capitulos/12-modelos-linguagem/capitulo.qmd#fig-u12-percurso) |
| N01 · representações | [12.2](../../capitulos/12-modelos-linguagem/capitulo.qmd#fig-u12-vetores) |
| N02 · instrução auditável | [12.3](../../capitulos/12-modelos-linguagem/capitulo.qmd#fig-u12-prompt) |
| N03 · cadeia de recuperação | [12.4](../../capitulos/12-modelos-linguagem/capitulo.qmd#fig-u12-rag) |
| N04 · auditoria | [12.5](../../capitulos/12-modelos-linguagem/capitulo.qmd#fig-u12-auditoria) |
| N05 · experimento controlado | [12.6](../../capitulos/12-modelos-linguagem/capitulo.qmd#fig-u12-oficina) |

## Decisão

Redação integral e prova HTML preparadas para leitura-piloto. Foram conferidas seis figuras, oito tabelas, quatro listagens, remissões e os três arquivos distribuídos. Em Chromium, foram testados navegação por teclado, recursos locais sem rede e refluência a 390, 640 e 1.280 pixels. A avaliação automatizada do conteúdo principal pelo axe não apontou violações. A leitura externa e a sessão manual com leitor de tela permanecem pendentes para o fechamento editorial.
