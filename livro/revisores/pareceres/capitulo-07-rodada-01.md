# Capítulos 7 e 8 · Revisão da divisão e matriz de cobertura

Revisão editorial interna de 30 de novembro de 2026. A revisão cotejou o [programa atualizado](../../../notes/contexto_disciplina.md#unidade-7--o-que-queremos-prever-a-escolha-entre-regressão-e-classificação) com os [laboratórios da Unidade 7](../../../unidade_07/README.md) e os [laboratórios da Unidade 8](../../../unidade_08/README.md). Os arquivos dos laboratórios foram consultados na versão `3ec88c4`.

## Oito perfis

| Perfil | Verificação |
|---|---|
| Arquitetura editorial | O Capítulo 7 formula a tarefa com jornais e municípios, compara número e classe e termina com a especificação. O Capítulo 8 ajusta regressão e classificação, avalia as duas tarefas em casos reservados e estende o protocolo a documentos. |
| Rigor metodológico | Os ajustes aos 150 casos servem para ler o modelo e os diagnósticos internos. A avaliação ajusta modelos novos em 90 casos, escolhe o limiar em 30 e mede as duas tarefas nos mesmos 30 casos reservados. O teste textual compara procedimentos fixados e explicita a sobreposição de moldes. |
| Humanidades Digitais e crítica das fontes | As bases são simuladas. A crítica acompanha a definição de acesso cultural, a disponibilidade dos preditores, a anotação da relevância e a inspeção dos erros por período. |
| Didática e autonomia | Os dois capítulos trazem casos de passagem, dados acessíveis e atividades comentadas. O teste municipal usa erros de sinais opostos e uma classificação que empata em acurácia com a linha de base, mas muda o custo. |
| Reprodutibilidade | Os cinco blocos do Capítulo 8 foram executados em sequência com os CSVs distribuídos. Os diagramas e os resultados gráficos dos laboratórios foram conferidos com o inventário. |
| Edição acadêmica | Os números apresentados vêm da execução e os capítulos relacionam as definições e escolhas técnicas às referências de regressão e classificação das duas unidades. A nova versão do programa, o sumário e as remissões usam a mesma divisão. |
| Edição digital e acessibilidade | Figuras, tabelas, listagens, fórmulas e links entre capítulos foram conferidos na edição HTML. Os arquivos de dados e imagens acompanham a edição. |
| Cobertura | Os tópicos de ajuste e diagnóstico antes previstos na Unidade 7 estão localizados no Capítulo 8. A matriz preserva os conteúdos de classificação textual e identifica o destino de cada conjunto de laboratórios. |

## Matriz de cobertura

U7 e U8 indicam itens numerados do conteúdo programático atualizado. Os números de laboratório acompanham a ordem dos notebooks em cada unidade.

| Origem | Conteúdo no livro | Evidência |
|---|---|---|
| U7 1–2, guia 07 | [Da pergunta ao problema de previsão](../../capitulos/07-regressao/capitulo.qmd#numero-ou-classe) | Tempo de revisão, relevância de artigos, definição da resposta, preditores e dois problemas nos mesmos municípios. |
| U7 3–4 | [Quando formular como regressão ou classificação](../../capitulos/07-regressao/capitulo.qmd#escolher-a-tarefa) | Probabilidade, regra de triagem, perda de informação ao recortar a taxa e relevância do erro. |
| U7 5–6, guia e oficina 07 | [O que precisaremos explicar](../../capitulos/07-regressao/capitulo.qmd#o-que-explicar) e [especificação](../../capitulos/07-regressao/capitulo.qmd#especificacao-da-tarefa) | Diferença entre prever, interpretar a saída e atribuir um efeito, com ficha do projeto. |
| U8 1, laboratórios 01–03 da Unidade 7 | [Regressão linear](../../capitulos/08-classificacao/capitulo.qmd#regressao-linear) | Ajuste simples e múltiplo, inclinação, referência regional e interação. |
| U8 2, laboratórios 01 e 03 da Unidade 7 | [Diagnóstico](../../capitulos/08-classificacao/capitulo.qmd#diagnostico-linear) e [limites causais](../../capitulos/08-classificacao/capitulo.qmd#causalidade-e-limites) | Resíduos, R², alavancagem, análise de M150 e sensibilidade na mesma base. |
| U8 3, laboratório 04 da Unidade 7 e laboratório 03 da Unidade 8 | [Classificação binária](../../capitulos/08-classificacao/capitulo.qmd#regressao-logistica) | Codificação, padronização, probabilidade, chance, logito, limiares e calibração. |
| U8 4, guia e laboratório 01 da Unidade 8 | [Corpus e rótulos](../../capitulos/08-classificacao/capitulo.qmd#corpus-e-rotulos) | Guia, acordo bruto, kappa, adjudicação e inspeção do piloto. |
| U8 5–6, laboratório 02 da Unidade 8 | [Treino, validação e teste](../../capitulos/08-classificacao/capitulo.qmd#treino-validacao-teste) e [teste municipal](../../capitulos/08-classificacao/capitulo.qmd#teste-municipal) | Partições, validação interna, linhas de base e vazamento por entrada, transformação ou escolha. |
| U8 7 | [Erros da regressão](../../capitulos/08-classificacao/capitulo.qmd#erros-de-regressao) | MAE e RMSE, dois erros assinados e comparação com a média de treino. |
| U8 8, laboratório 03 da Unidade 8 | [Erros da classificação](../../capitulos/08-classificacao/capitulo.qmd#erros-de-classificacao) e [métricas textuais](../../capitulos/08-classificacao/capitulo.qmd#metricas-e-modelos-textuais) | Matriz de confusão, custos, métricas, calibração e desbalanceamento. |
| U8 9, laboratórios 03–04 da Unidade 8 | [Modelos textuais](../../capitulos/08-classificacao/capitulo.qmd#metricas-e-modelos-textuais) | Árvore, metadados, TF-IDF ajustado no treino e introdução conceitual aos embeddings. |
| U8 10, laboratórios 03–05 da Unidade 8 e oficina da Unidade 7 | [Explicabilidade](../../capitulos/08-classificacao/capitulo.qmd#explicabilidade), [auditoria](../../capitulos/08-classificacao/capitulo.qmd#auditoria-textual) e [oficina](../../capitulos/08-classificacao/capitulo.qmd#oficina-modelos) | Decomposição local, dois períodos, leitura de erros, sobreposição de moldes e decisão de uso. |

## Inventário visual

| Origem | Figuras no livro |
|---|---|
| Unidade 7 · diagramas do guia e da oficina | [Percurso](../../capitulos/07-regressao/capitulo.qmd#fig-u07-percurso) e [cadeia da pesquisa](../../capitulos/07-regressao/capitulo.qmd#fig-u07-oficina). |
| Unidade 7 · reta | [Dispersão](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-dispersao), [esquema](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-reta-esquema) e [ajuste](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-reta-renda). |
| Unidade 7 · múltipla e diagnóstico | [Controle](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-controle), [esquema da interação](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-interacao-esquema), [curvas](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-interacao), [esquema de diagnóstico](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-diagnostico-esquema) e [painéis](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-diagnostico). |
| Unidade 7 · logística | [Chance e logito](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-chance) e [curva](../../capitulos/08-classificacao/capitulo.qmd#fig-u07-curva). |
| Unidade 8 · diagramas | [Percurso](../../capitulos/08-classificacao/capitulo.qmd#fig-u08-percurso), [anotação](../../capitulos/08-classificacao/capitulo.qmd#fig-u08-anotacao), [partição](../../capitulos/08-classificacao/capitulo.qmd#fig-u08-particao), [matriz](../../capitulos/08-classificacao/capitulo.qmd#fig-u08-matriz-esquema), [representações](../../capitulos/08-classificacao/capitulo.qmd#fig-u08-representacoes) e [oficina](../../capitulos/08-classificacao/capitulo.qmd#fig-u08-oficina). |
| Unidade 8 · saída gráfica | [Matriz de confusão da árvore](../../capitulos/08-classificacao/capitulo.qmd#fig-u08-confusao-arvore). |

## Decisão

Manuscritos e edição HTML preparados para leitura-piloto. A prova no Chromium conferiu navegação por teclado, remissões entre capítulos, refluência em 390, 640 e 1.280 pixels, imagens e fórmulas sem rede. O axe concluiu as verificações automatizadas no conteúdo principal sem apontar violações. Os notebooks e slides mantêm a organização atual e os links do livro encaminham o leitor ao laboratório pertinente. A leitura externa e a sessão manual com leitor de tela permanecem pendentes para o fechamento editorial.
