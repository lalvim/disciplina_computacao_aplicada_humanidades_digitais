---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 8"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 8

## Como ajustar modelos e avaliar seus erros?

**Problema orientador:** como descobrir o que um modelo de regressão ou classificação acerta em casos novos?

[Capítulo no livro](../livro/capitulos/08-classificacao/capitulo.qmd) · [Guia e notebooks](../unidade_08/README.md)

---

# Agenda

1. Ajustar regressão linear e logística
2. Separar treino, validação e teste
3. Comparar erros numéricos e de classificação
4. Classificar documentos e explicar erros
5. Produzir e auditar um protótipo

---

# A mesma base, duas avaliações

Vamos retomar os **150 municípios fictícios**. A resposta numérica registra equipamentos por 100 mil habitantes. A resposta binária registra presença cadastrada de biblioteca.

[CSV municipal](../unidade_07/dados/municipios_culturais.csv) · [Definições e registros de exemplo](../livro/capitulos/07-regressao/capitulo.qmd#base-municipal)

---

<!-- _class: divisor -->

# 1 · Como a regressão linear aprende uma reta?

Estimamos uma quantidade e depois conferimos a distância entre o número previsto e o observado.

---

<!-- _class: exemplo -->

# Qual reta deixa os pontos mais perto?

As duas retas tentam prever os mesmos três valores. Compare as diferenças verticais e some seus quadrados.

![centralizada w:1100 Os mesmos pontos observados, com valores 1, 2 e 4, são comparados a duas retas. A primeira prevê 1, 2, 3 e soma 1 nos resíduos ao quadrado. A segunda prevê 2, 2, 2 e soma 5.](imagens/unidade_08/02_minimos_quadrados_passos.svg)

Entre estas duas retas, a A deixa o menor erro quadrático. O ajuste procura o menor erro entre todas as retas do modelo.

---

# Mínimos quadrados ajusta o modelo

Para cada município, o modelo simples prevê $\hat y=\beta_0+\beta_1 x$. O ajuste escolhe a reta que minimiza a soma dos resíduos ao quadrado no treino.

![centralizada w:850 Pontos observados, reta ajustada e distâncias verticais dos resíduos](../unidade_07/imagens/01_reta_residuos.svg)

---

# Leia a inclinação na unidade da pergunta

Se duas rendas diferem em 500 unidades, a diferença prevista é **500 × inclinação**. O resultado está em equipamentos por 100 mil habitantes.

O intercepto é o valor previsto para renda zero. Confira se essa renda faz parte da faixa observada antes de interpretar.

---

# Regressão múltipla compara perfis condicionais

Para estimar a diferença associada à renda, o modelo pode comparar previsões mantendo urbanização, escolaridade e distância constantes.

Se região entra no modelo, os coeficientes das categorias expressam diferenças em relação à **região de referência**, mantidos os demais termos.

[Perfis, categorias e referência](../livro/capitulos/08-classificacao/capitulo.qmd#regressao-multipla)

---

# Interações deixam a inclinação variar

Uma interação entre urbanização e escolaridade permite que a diferença prevista por ponto de urbanização dependa da escolaridade.

Compare perfis, por exemplo **8 e 12 anos de escolaridade**, dentro da faixa observada.

[Exemplo de interação e previsões para perfis](../livro/capitulos/08-classificacao/capitulo.qmd#interacao)

---

# Diagnóstico · Onde a reta erra?

Em um gráfico de **resíduo × previsto**, procure curvatura, dispersão variável e casos extremos. Um caso com **alavancagem** tem combinação incomum de preditores.

O **R²** compara o erro quadrático do modelo com o da média na amostra usada. Compare também o desempenho em dados reservados.

[Resíduos, alavancagem e sensibilidade](../livro/capitulos/08-classificacao/capitulo.qmd#diagnostico-linear)

---

<!-- _class: atividade -->

# U08-A01 · Leia um resíduo antes de excluir

**Em aula:** 12 min

Use o laboratório para identificar o caso M150. Compare os ajustes com e sem esse registro e indique uma evidência que justificaria qualquer exclusão.

[Notebook da atividade](../unidade_08/01_regressao_linear_e_diagnostico.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U08-A01

**M150:** 8,40 observados, 4,357 previstos e resíduo de +4,043 no modelo com interação.

| Ajuste | RMSE avaliado nos mesmos 149 casos |
|---|---:|
| Incluindo M150 no ajuste | 0,549 |
| Refazendo o ajuste sem M150 | 0,548 |

A mudança de RMSE é pequena. Uma exclusão exige uma justificativa, como erro de registro confirmado ou regra de inclusão definida antes da análise.

---

<!-- _class: divisor -->

# 2 · Como a logística chega à classe?

Começamos por uma probabilidade estimada e aplicamos uma regra de decisão.

---

<!-- _class: exemplo -->

# Como a logística transforma sinais em probabilidade

A regressão logística começa combinando os preditores. A curva em S converte esse resultado em probabilidade.

![centralizada w:1100 Dos preditores sai um escore sem limite fixo. A função logística transforma o escore zero em probabilidade 0,50. Com um corte hipotético de 0,70, a classe atribuída seria não encaminhar.](imagens/unidade_08/03_logistica_probabilidade.svg)

---

# Probabilidade, chance e logito

Se $p=0{,}75$, a **chance** $p/(1-p)$ é 3, ou três ocorrências para uma não ocorrência. O **logito** é o logaritmo dessa chance.

Na regressão logística, o logito é uma combinação linear dos preditores. A função logística devolve a probabilidade entre 0 e 1.

![centralizada w:620 Curva logística que converte a combinação linear em uma probabilidade](imagens/unidade_07/04_curva_logistica.svg)

---

# Interprete duas probabilidades

Elevar a chance pelo mesmo fator pode produzir **variações diferentes em pontos percentuais**. Vale apresentar as probabilidades previstas para perfis comparáveis.

Para transformar a probabilidade de presença de biblioteca em classe, declaramos um limiar e o definimos na validação.

[Probabilidade, chance e perfis](../livro/capitulos/08-classificacao/capitulo.qmd#probabilidade-estimada)

---

<!-- _class: divisor -->

# 3 · Como reservar casos para avaliação?

A ordem das etapas protege a avaliação do uso repetido do gabarito.

---

<!-- _class: exemplo -->

# Separe os casos antes de ajustar

No exemplo municipal, cada município entra em uma única partição. Repare em qual momento o teste pode ser consultado.

![centralizada w:1100 90 municípios ajustam o modelo, 30 orientam as escolhas na validação e outros 30 ficam reservados para o teste final.](../livro/capitulos/08-classificacao/imagens/02_treino_teste.svg)

---

# Treino, validação e teste

| Partição | Uso | Municípios |
|---|---|---:|
| Treino | Ajustar modelos e pré-processamento | 90 |
| Validação | Comparar alternativas e escolher o limiar | 30 |
| Teste | Avaliar a regra depois de fixadas as escolhas | 30 |

Faça a linha de base e o modelo preverem os **mesmos casos reservados**.

---

# A divisão imita o uso futuro

Use **estratificação** quando precisa conservar proporções de classes. Use **grupos** quando documentos relacionados poderiam cair dos dois lados. Use **ordem temporal** quando os dados novos chegam depois.

Na validação cruzada, alterne as partes de validação dentro do conjunto de desenvolvimento e mantenha o teste reservado.

---

<!-- _class: exemplo -->

# Um resultado alto pode revelar vazamento

No corpus de textos simulados, dividir registros ao acaso deu **F1 = 0,935** na validação. Separar por molde, sem sobreposição, deu **0,539** nos mesmos 68 registros.

Para avaliar novos moldes, ajuste vocabulário, pesos TF-IDF e modelo somente na parte de treino de cada rodada.

[Experimento e teste por molde](../livro/capitulos/08-classificacao/capitulo.qmd#validacao-agrupada)

---

<!-- _class: atividade -->

# U08-A02 · Proteja o conjunto reservado

**Em aula:** 12 min

Você quer classificar páginas de jornais inéditos. Que unidade deve ficar inteiramente em uma partição? Justifique quando também reservaria um período posterior.

[Notebook da atividade](../unidade_08/02_treinamento_teste_e_linha_de_base.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U08-A02

Agrupe as páginas pelo **jornal** se a meta é generalizar a periódicos inéditos. Todas as páginas de um mesmo jornal ficam na mesma partição.

Se o uso é em anos posteriores e pode haver mudança no vocabulário, reserve também uma época futura. Documente como conciliou as restrições de jornal e tempo antes do ajuste.

---

<!-- _class: divisor -->

# 4 · Que modelo erra, quanto e em que sentido?

Medimos os erros das duas tarefas no mesmo teste municipal.

---

# Primeiro, a linha de base

**Regressão:** prever para todos a média da resposta no treino.

**Classificação:** prever sempre a categoria mais frequente no treino.

Essas regras estimam o desempenho que podemos obter sem usar as características dos casos.

---

# Erro assinado, MAE e RMSE

**Erro assinado:** observado − previsto. Valor positivo indica subestimativa.

**MAE:** média dos valores absolutos dos erros.

**RMSE:** raiz da média dos erros ao quadrado, mais sensível aos erros grandes.

MAE e RMSE conservam a unidade da resposta.

---

<!-- _class: exemplo -->

# Compare os erros numéricos no teste

| Modelo | MAE | RMSE |
|---|---:|---:|
| Média do treino | 0,599 | 0,695 |
| Regressão linear múltipla | 0,382 | 0,462 |

Resultado em equipamentos por 100 mil habitantes, nos 30 municípios reservados.

[Tabela de erros de regressão](../livro/capitulos/08-classificacao/capitulo.qmd#erros-de-regressao)

---

<!-- _class: exemplo -->

# Quais municípios o resumo pede para abrir?

| Município | Observado | Previsto | Erro assinado |
|---|---:|---:|---:|
| M055 | 4,73 | 3,597 | +1,133 |
| M131 | 2,90 | 3,848 | −0,948 |

Que erro preocupa mais se a estimativa orientar a distribuição de recursos? Que dados você conferiria?

---

# A validação escolheu o limiar de classificação

Para o teste didático, um falso positivo custa **1** e um falso negativo, **2**.

| Limiar | 0,35 | 0,50 | 0,65 |
|---|---:|---:|---:|
| Custo na validação | 15 | 16 | 16 |

Fixamos **0,35** antes de olhar o teste.

---

<!-- _class: exemplo -->

# A mesma acurácia pode esconder decisões distintas

| Regra | VN | FP | FN | VP | Custo |
|---|---:|---:|---:|---:|---:|
| Maioria do treino | 0 | 10 | 0 | 20 | 10 |
| Logística a 0,35 | 1 | 9 | 1 | 19 | 11 |

As duas acertam **20 de 30**. Com os custos adotados, a linha de base teve custo menor.

[Erros e casos do teste municipal](../livro/capitulos/08-classificacao/capitulo.qmd#erros-de-classificacao)

---

# Precisão, revocação e F1

Para a logística no teste, leia a classe **biblioteca presente** como positiva.

- **Precisão:** entre os 28 previstos como positivos, 19 acertaram (67,9%).
- **Revocação:** entre os 20 positivos observados, 19 foram encontrados (95%).
- **F1:** média harmônica das duas medidas (79,2%).

Leia as contagens para avaliar efeitos do desbalanceamento.

---

# Calibração confere o significado das probabilidades

Se muitas previsões ficam perto de **0,70**, que proporção de positivos encontramos entre esses casos? Compare as probabilidades com as frequências observadas em faixas e mostre o tamanho de cada faixa.

[Gráfico de calibração e limites em grupos pequenos](../livro/capitulos/08-classificacao/capitulo.qmd#validacao-agrupada)

---

<!-- _class: atividade -->

# U08-A03 · Faça uma decisão com os erros

**Em aula:** 14 min

Calcule o custo de cada regra no teste com falso positivo de custo 2 e falso negativo de custo 1. Explique por que essa análise de sensibilidade não redefine o limiar já avaliado.

[Notebook da atividade](../unidade_08/02_avaliacao_municipal.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U08-A03

| Regra | Falsos positivos | Falsos negativos | Custo (2 × FP + FN) |
|---|---:|---:|---:|
| Maioria | 10 | 0 | 20 |
| Logística a 0,35 | 9 | 1 | 19 |

A troca de custos muda a preferência neste teste. Para escolher um novo limiar, use uma validação e preserve uma avaliação independente.

---

<!-- _class: divisor -->

# 5 · O que muda quando a entrada é texto?

Os rótulos passam pela anotação. A preparação do texto também faz parte do ajuste.

---

<!-- _class: exemplo -->

# Corpus fictício de classificação

- **Unidade de observação:** 160 documentos simulados.
- **Estratos:** dois períodos; Capital e Interior.
- **Rótulo:** 80 relevantes e 80 não relevantes segundo regra didática.
- **Amostra de anotação:** 32 textos julgados por dois anotadores e adjudicados.

O corpus foi gerado para produzir erros e diferenças de desempenho investigáveis.
Não avalia grupos sociais, acervos ou classificadores reais.

---

# Um guia mínimo de anotação

| Elemento | Pergunta |
|---|---|
| definição | o que conta como relevante? |
| inclusão | que evidência é suficiente? |
| exclusão | o que parece próximo, mas fica fora? |
| contexto | frase, parágrafo ou excerto inteiro? |
| caso limítrofe | que exemplo exige justificativa? |
| adjudicação | como resolver desacordo sem apagá-lo? |

---

# Discordâncias revelam fronteiras

| Caso | Tensão interpretativa |
|---|---|
| D004 | concerto e exposição: há relação suficiente com saúde? |
| D006 | festa literária: uma pessoa incluiu sem evidência temática clara |
| D019 | vacinação: ambos excluíram, mas a adjudicação incluiu |
| D023 | higiene durante festa comunitária: central ou lateral? |
| D031 | prevenção: um anotador excluiu apesar do vocabulário substantivo |

A discordância pode revelar falha do guia ou erro de aplicação.

---

# Dois anotadores tornam a regra testável

Calcule o acordo bruto e use **kappa** para ajustar o acordo observado pelo esperado a partir das frequências marginais. Leia as discordâncias para revisar a definição.

Na **adjudicação**, documente o parecer final e a evidência usada para resolver cada caso difícil.

[Laboratório com guia e concordância](../unidade_08/01_categorias_anotacao_e_concordancia.ipynb)

---

<!-- _class: exemplo -->

# Uma árvore leva o caso por um ramo de cada vez

Acompanhe dois trechos por uma árvore ilustrativa. Em cada nó, o caso segue pelo ramo que corresponde à resposta.

![centralizada w:1100 Uma pergunta divide os trechos em dois ramos. Se o texto relata uma ação de saúde, segue para o rótulo relevante. Se menciona o hospital só no endereço, segue para o rótulo não relevante. A regra é ilustrativa.](imagens/unidade_08/04_arvore_decisao.svg)

---

# Árvore, TF-IDF e embeddings

Uma **árvore** produz regras de divisão, por exemplo a partir de metadados. A **logística textual** pode aprender com pesos TF-IDF.

**Embeddings** oferecem uma representação aprendida do trecho. Compare as alternativas com a mesma partição e preserve a versão do modelo que criou os vetores.

---

# O modelo textual supera as bases — nesta divisão

| Método | Acurácia | Precisão | Revocação | F1 |
|---|---:|---:|---:|---:|
| linha de base | 0,500 | 0,000 | 0,000 | 0,000 |
| árvore de metadados | 0,475 | 0,476 | 0,500 | 0,488 |
| TF-IDF + logística | 0,950 | 1,000 | 0,900 | 0,947 |

O desempenho alto exige perguntar se o vocabulário continuará válido em outra
coleção ou período.

---

# Os dois erros são conceitualmente úteis

D001 e D133 combinam:

- anúncio de remédio;
- programação cultural;
- marca vocabular de período;
- adjudicação como relevante.

Talvez o modelo tenha falhado. Talvez a categoria tenha uma fronteira instável.
Talvez contexto adicional seja necessário. A leitura qualitativa distingue hipóteses.

---

<!-- _class: atividade -->

# U08-A04 · Leia os erros de texto

**Em aula:** 12 min

Confira a matriz e abra exemplos dos tipos de erro encontrados. Se um tipo de erro tiver contagem zero, registre isso e procure um caso de contraste em outra regra ou na validação. Que ajuste no guia ou na representação você avaliaria?

[Notebook da atividade](../unidade_08/04_classificacao_textual_tfidf_e_embeddings.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U08-A04

| Tipo de erro | Resultado no teste da logística com TF-IDF | O que fazer |
|---|---|---|
| Falso negativo | D001 e D133, anúncios anotados como relevantes | Releia um caso e confira a regra sobre pertinência dos anúncios. |
| Falso positivo | Zero casos | Registre a contagem e procure um contraste em outra regra ou na validação. |

Teste a regra revisada em dados de validação com casos mistos.

---

# Explicação global e explicação de um caso

**Global:** compare coeficientes em escalas adequadas ou previsões de perfis.

**Local:** abra um erro, confira os campos e examine que termos ou características puxaram a previsão.

Em dados observacionais, a explicação descreve o comportamento aprendido pelo modelo. Causalidade exige evidência adicional.

[Explicações globais e locais](../livro/capitulos/08-classificacao/capitulo.qmd#explicacao-global-local)

---

# Auditoria por grupo e tipo de caso

Compare métricas e erros por período, origem ou outra categoria pertinente. Mostre o tamanho de cada grupo e abra exemplos de erro típico e de fronteira.

Investigue se as diferenças podem vir de cobertura, do guia de anotação ou de mudanças no acervo.

---

<!-- _class: divisor -->

# 6 · Oficina de prototipagem

Retome a ficha da Unidade 7. A entrega mostra em que condições o protótipo serviria ao projeto.

---

<!-- _class: atividade -->

# U08-A05 · Entregue um protótipo comparável

**Em aula:** 45 min

Declare as partições, compare linha de base e um modelo, calcule os erros no teste, abra dois casos e justifique uso, revisão ou adiamento do protótipo. Para resposta numérica, use o laboratório municipal.

[Notebook da atividade](../unidade_08/05_oficina_classificacao.ipynb)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U08-A05

**Exemplo municipal.** Use 90 municípios para treino, 30 para validação e 30 para teste.

| Modelo | MAE no mesmo conjunto de teste |
|---|---:|
| Média do treino | 0,599 |
| Regressão linear múltipla | 0,382 |

**Casos:** a regressão subestima M055 em 1,133 e superestima M131 em 0,948. Antes de usar o resultado, confira o desempenho em novos municípios e por região.

---

# Saída · Que decisão os erros sustentam?

Registre **uma métrica**, **um caso que exige conferência** e **uma condição de uso**. Se a linha de base teve desempenho melhor para o objetivo, mostre qual evidência mudaria a escolha.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“No teste municipal, a classificação pela maioria teve custo 10 e a logística, 11, sob os custos escolhidos na aula. Revisaria o falso negativo M093. Reconsideraria o uso quando um teste independente mostrasse menor custo no contexto pretendido.”

---

<!-- _class: referencias -->

# Leituras e prática para continuar

- [Regressão linear e diagnóstico](../livro/capitulos/08-classificacao/capitulo.qmd#regressao-linear)
- [O teste municipal para as duas tarefas](../livro/capitulos/08-classificacao/capitulo.qmd#teste-municipal)
- [Quando as respostas são contagens ou vêm de grupos](../livro/capitulos/08-classificacao/capitulo.qmd#contagens-e-grupos)
- [Avaliação municipal completa](../unidade_08/02_avaliacao_municipal.ipynb) · [Classificação textual completa](../unidade_08/04_classificacao_textual_tfidf_e_embeddings.ipynb)
