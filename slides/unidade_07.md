---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 7"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 7

## O que queremos prever?

**Problema orientador:** como formular uma previsão com resposta observável e erro interpretável?

[Capítulo no livro](../livro/capitulos/07-regressao/capitulo.qmd) · [Guia e notebooks](../unidade_07/README.md)

---

# Agenda

1. Definir para quem, para quando e para quê prever
2. Escolher entre resposta numérica e categórica
3. Examinar a base municipal e o significado de errar
4. Especificar uma tarefa na oficina

---

# O que você vai entregar

Uma **ficha da tarefa** que outro pesquisador consiga avaliar. Ela declara uso, unidade, resposta, horizonte, preditores e um exemplo de erro relevante.

![centralizada w:920 Caminho da pergunta de pesquisa à especificação, ao diagnóstico e à interpretação](../unidade_07/imagens/00_percurso_modelo.svg)

---

<!-- _class: exemplo -->

# Antes do método, olhe a decisão

Um arquivo digitalizado chega com milhares de páginas. A equipe precisa **estimar horas de revisão** e **encaminhar páginas difíceis à equipe especializada**.

A mesma coleção dá origem a duas previsões.

---

<!-- _class: atividade -->

# U07-A01 · Duas perguntas para um acervo

**Em aula:** 8 min

Em dupla, proponha uma resposta que ajude a distribuir o tempo de revisão e outra que ajude a distribuir os documentos. Digam qual registro mostraria depois se cada previsão acertou.

[Notebook da atividade](../unidade_07/00_guia_da_unidade.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U07-A01

| Decisão | Resposta prevista | Como conferir |
|---|---|---|
| Reservar tempo de equipe | Minutos de revisão por lote | Compare com o tempo lançado no registro de trabalho. |
| Distribuir documentos | Revisão especializada ou habitual por documento | Compare com a triagem humana registrada segundo o guia. |

---

<!-- _class: divisor -->

# 1 · Para quem e para quando prever?

A previsão precisa chegar a tempo de orientar uma decisão.

---

# A decisão dá forma à tarefa

**Quem usa:** a coordenação do acervo.

**Quando usa:** na chegada de cada lote.

**O que faz:** reserva horas na escala ou encaminha o documento para revisão especializada.

---

# Qual unidade terá uma previsão?

A página pode receber uma classe de triagem. O lote pode receber uma previsão de horas totais.

A unidade usada para planejar precisa corresponder aos registros que serão observados depois.

---

# O momento da decisão separa os campos

| Antes da triagem | Depois da triagem |
|---|---|
| Número de páginas e sinais do OCR | Minutos de revisão |
| Idioma registrado e resolução | Correções feitas pela equipe |

Incluir um campo da segunda coluna na previsão da chegada do lote daria ao sistema informação do futuro.

---

<!-- _class: exemplo -->

# Economia · Quando o mês seguinte começa?

Se queremos saber as admissões de **abril** no fechamento de **março**, podemos usar os meses já publicados. O próprio total de abril só será conhecido no futuro.

Se a publicação de março atrasar, o horizonte continua o mesmo e o conjunto de dados disponíveis muda.

[Caso completo](../livro/capitulos/15-aplicacoes/capitulo.qmd#aplicacao-economia)

---

# O que pode virar preditor?

Um campo entra na lista quando tem definição, cobertura e disponibilidade no momento de uso.

Registre a data de consulta. Uma versão futura do cadastro pode trazer valores revisados que a equipe ainda desconhecia.

---

<!-- _class: atividade -->

# U07-A02 · Desenhe a linha do tempo

**Em aula:** 10 min

Para uma previsão do seu acervo, marque chegada, decisão e observação da resposta. Escolha três campos e indique quando ficam disponíveis.

[Notebook da atividade](../unidade_07/00_guia_da_unidade.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U07-A02

| Momento | Informação | Papel |
|---|---|---|
| Chegada | Número de páginas e proporção de caracteres suspeitos no OCR | Dois campos disponíveis para prever. |
| Triagem | Minutos estimados para o lote | Previsão usada para distribuir a equipe. |
| Depois da revisão | Minutos efetivamente registrados | Terceiro campo: resposta usada para conferir o erro. |

---

<!-- _class: divisor -->

# 2 · Quando a resposta é numérica?

A medida conserva magnitude e unidade. O erro também pode ser lido nessa escala.

---

# Regressão estima uma quantidade

**Pergunta:** quantos minutos a equipe deverá reservar para este documento?

Uma regressão fornece um número na unidade escolhida. A forma de ajustar o modelo será estudada na Unidade 8.

[Resposta numérica e categórica](../livro/capitulos/07-regressao/capitulo.qmd#numero-ou-classe)

---

<!-- _class: exemplo -->

# Da estimativa ao erro

| Documento | Estimativa | Observado |
|---|---:|---:|
| Exemplo de revisão | 12 min | 15 min |

A equipe reservou **3 minutos a menos**. Uma superestimativa da mesma magnitude teria a mesma distância numérica, mas outra consequência na escala.

---

# Do tempo de revisão à taxa municipal

Quando a pergunta é sobre a oferta comparável entre municípios, a resposta pode ser **equipamentos culturais por 100 mil habitantes**.

Declare o ano, o que conta como equipamento e de onde vem o denominador.

---

<!-- _class: atividade -->

# U07-A03 · Qual erro mudaria a decisão?

**Em aula:** 12 min

Compare uma subestimativa de 3 minutos numa revisão curta e numa revisão longa. Discuta quando o erro absoluto basta e quando importa sua proporção.

[Notebook da atividade](../unidade_07/01_resposta_numerica.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U07-A03

| Documento | Tempo observado | Tempo previsto | Subestimativa | Erro em relação ao observado |
|---|---:|---:|---:|---:|
| Curto | 5 min | 2 min | 3 min | 60% |
| Longo | 60 min | 57 min | 3 min | 5% |

Use minutos para planejar horas de equipe e proporções para comparar o impacto em documentos de durações distintas.

---

<!-- _class: divisor -->

# 3 · Quando a resposta é uma classe?

Uma categoria operacional organiza a ação. O rótulo precisa de um critério observável.

---

# Classificação atribui uma categoria

Para encaminhar documentos, podemos prever **revisão especializada** ou **revisão habitual**.

Em outro problema, podemos prever **sim** ou **não** para presença cadastrada de biblioteca pública. O guia precisa dizer o que conta como biblioteca presente.

---

# Rótulos vêm de uma regra

Se uma biblioteca fechou para reforma, como o cadastro registra a situação na data de referência? E se a situação estiver sem preenchimento?

Escreva a regra e reserve uma categoria de informação ausente para a auditoria.

---

# Probabilidade, decisão e resposta observada

| Informação | Exemplo de triagem |
|---|---|
| Probabilidade estimada | 0,72 de revisão especializada |
| Regra de decisão | Encaminhar quando a probabilidade é ≥ 0,70 |
| Classe atribuída | Encaminhar |
| Resposta observada | Parecer registrado pela equipe |

O valor 0,70 foi escolhido para este exemplo.

---

<!-- _class: exemplo -->

# Alterar o limiar muda a fila

Se o limiar passa de **0,70** para **0,80**, um documento com probabilidade **0,72** deixa de ser encaminhado.

Quanto custa revisar um documento habitual? Quanto custa deixar passar um documento que precisava de especialista?

---

# Transformar um número em rótulo apaga diferenças

Com a regra **pelo menos 4 equipamentos por 100 mil habitantes**, taxas de 1,5 e 3,9 ficam na mesma classe.

A categoria pode orientar um encaminhamento. Guarde a medida de origem se a magnitude ainda interessar.

---

<!-- _class: atividade -->

# U07-A04 · Escreva a regra da classe

**Em aula:** 12 min

Defina o positivo para um caso do seu projeto. Inclua um exemplo que entra, um que fica de fora e um que pede adjudicação.

[Notebook da atividade](../unidade_07/02_resposta_categorica.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U07-A04

**Regra para positivo:** revisão especializada quando a imagem e o OCR deixam uma passagem central ilegível segundo o guia.

| Caso | Decisão | Evidência |
|---|---|---|
| Coluna cortada com parte de um nome decisivo | Entra | A perda impede ler informação central. |
| Espaço duplicado em passagem legível | Fica de fora | A passagem pode ser lida na revisão habitual. |
| Grafia histórica parcialmente legível | Adjudicação | Outra pessoa consulta a imagem. Registre consenso ou dúvida. |

---

<!-- _class: divisor -->

# 4 · Duas perguntas na mesma base

O cadastro municipal permite examinar quando mudamos de tarefa mesmo mantendo as linhas.

---

# O que representa uma linha?

**150 municípios fictícios**, distribuídos em cinco categorias regionais, em um recorte didático. Cada linha tem um identificador, características observadas e as duas respostas possíveis.

[CSV municipal](../unidade_07/dados/municipios_culturais.csv) · [Dicionário](../unidade_07/dados/dicionario_dados.csv) · [Proveniência](../unidade_07/dados/proveniencia.json)

---

<!-- _class: exemplo -->

# Três municípios para conferir

| Município | Equipamentos por 100 mil habitantes | Biblioteca cadastrada |
|---|---:|---|
| M001 | 3,46 | Sim |
| M007 | 4,00 | Não |
| M150 | 8,40 | Sim |

[Base municipal e definições](../livro/capitulos/07-regressao/capitulo.qmd#base-municipal)

---

# Compare as duas respostas

| Se a equipe precisa… | Resposta | Tarefa |
|---|---|---|
| Estimar intensidade da oferta | Equipamentos por 100 mil habitantes | Regressão |
| Identificar municípios com biblioteca cadastrada | Sim ou não | Classificação |

A presença de biblioteca é uma variável observada no cadastro. O limiar de 4 seria uma regra para a taxa de equipamentos.

---

# Que tipo de erro você examinaria?

**Taxa:** compare previsto e observado e veja se a diferença afeta a decisão.

**Biblioteca:** diferencie prever presença para um município sem biblioteca de deixar passar um que a tem.

Dos 150 municípios fictícios, 99 têm biblioteca cadastrada e 51 não têm.

---

# Prever, interpretar e investigar causas

| Pergunta | Evidência necessária |
|---|---|
| Acerta em municípios novos? | Avaliação em casos reservados |
| Por que o modelo deu essa previsão? | Inspeção global ou local do modelo |
| Uma intervenção aumentaria a oferta? | Desenho de pesquisa que sustente a inferência causal |

---

<!-- _class: alerta -->

# Uma associação pode entrar pela construção do cadastro

Se municípios maiores registram mais atividades, o modelo pode usar um sinal de **capacidade de registro**.

Antes de interpretar a previsão como expressão da política cultural, investigue como o catálogo foi produzido e quais casos ficam de fora.

---

<!-- _class: atividade -->

# U07-A05 · Escolha a resposta municipal

**Em aula:** 12 min

Para uma equipe que precisa organizar visitas de conferência, escreva duas tarefas possíveis e escolha a mais adequada. Justifique com uma ação concreta.

[Notebook da atividade](../unidade_07/02_resposta_categorica.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U07-A05

| Tarefa | Resposta prevista | Decisão que apoia |
|---|---|---|
| Regressão | Equipamentos culturais por 100 mil habitantes | Comparar diferenças de oferta entre municípios. |
| Classificação | Presença de biblioteca | Selecionar municípios para visita conforme a regra de triagem. |

Se o objetivo da visita é conferir a presença da biblioteca, escolha a classificação. Priorize os casos em que a visita resolve uma dúvida ou verifica um registro.

---

<!-- _class: divisor -->

# 5 · Oficina de especificação

Use a pergunta do relatório-notebook para definir o trabalho que o modelo teria de realizar.

---

# Prepare a ficha

1. Pergunta, equipe que vai usar a previsão e decisão.
2. Unidade, resposta observável e horizonte.
3. Preditores disponíveis no momento de uso.
4. Erro relevante e evidência que ainda falta.

---

<!-- _class: atividade -->

# U07-A06 · Produto da oficina

**Em aula:** 40 min

Escolha uma tarefa do seu projeto ou adote o caso municipal. Preencha a ficha e inclua um caso numericamente ou categoricamente plausível, com previsão e resposta observada.

[Notebook da atividade](../unidade_07/03_oficina_especificacao.ipynb)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U07-A06

**Ficha-modelo**

| Campo | Exemplo preenchido |
|---|---|
| Decisão, unidade e horizonte | Planejar a escala na chegada de cada lote até o fim da revisão. |
| Entradas disponíveis | Número de páginas, idioma registrado e indicadores de OCR. |
| Resposta observada | Minutos de trabalho lançados pela equipe após a revisão. |
| Exemplo de erro | 12 min previstos e 15 min observados. Faltaram 3 min no planejamento. |

---

<!-- _class: exemplo -->

# Um exemplo de ficha para o acervo

**Uso:** reservar horas de revisão na chegada do lote.

**Resposta:** minutos registrados para cada lote, a serem conhecidos após a revisão.

**Antes da decisão:** número de páginas e indicadores do OCR.

**Erro prioritário:** subestimar o tempo a ponto de perder o prazo.

---

<!-- _class: atividade -->

# U07-A07 · Revisão por pares

**Em aula:** 10 min

Troque a ficha e aponte um preditor que pode chegar tarde ou um rótulo com definição ambígua. Peça uma revisão específica antes de devolver.

[Notebook da atividade](../unidade_07/03_oficina_especificacao.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U07-A07

**Parecer-modelo:** o campo “número de correções” é preenchido ao término da revisão. Na chegada, ele ainda está indisponível.

**Mudança pedida:** substitua por um indicador registrado pelo OCR antes da triagem e anote quando é calculado. Mantenha o total de correções como informação para a auditoria posterior.

---

# Saída · O que vamos levar para a Unidade 8?

Complete: **“Para decidir ___, quero prever ___, observado em ___; um erro relevante seria ___.”**

Na próxima unidade, essa ficha orientará a linha de base, a divisão dos dados, os modelos e a análise dos erros.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Para organizar a escala, quero prever os minutos de revisão de um lote, observados no registro da equipe após a revisão. Um erro relevante seria subestimar o tempo a ponto de perder o prazo.”

---

<!-- _class: referencias -->

# Leituras para continuar

- [Da pergunta à especificação](../livro/capitulos/07-regressao/capitulo.qmd#especificacao-da-tarefa)
- [Treino, validação e teste](../livro/capitulos/08-classificacao/capitulo.qmd#treino-validacao-teste)
- [Previsão mensal de admissões](../livro/capitulos/15-aplicacoes/capitulo.qmd#aplicacao-economia)
- [Oficina com a ficha completa](../unidade_07/03_oficina_especificacao.ipynb)
