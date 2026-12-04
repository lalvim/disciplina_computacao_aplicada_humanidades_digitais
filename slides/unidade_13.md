---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 13"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 13

## Validade, robustez e vieses

**Problema orientador:** que evidências permitem sustentar uma conclusão — e como seu alcance muda diante de outras medidas, especificações, grupos e contextos?

[Capítulo no livro](../livro/capitulos/13-validade/capitulo.qmd) · [Guia e notebooks](../unidade_13/README.md)

---

# Agenda

1. Auditar validade de construto, interna e externa
2. Combinar baseline, métricas e leitura de casos
3. Examinar robustez, sensibilidade e incerteza
4. Investigar diferenças entre grupos e contextos
5. Transformar ameaças em verificações e ações
6. Reescrever o alcance das conclusões

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- mapear conceito, indicador, transformação e inferência;
- distinguir validade de construto, interna e externa;
- comparar um modelo a um baseline informativo;
- interpretar matriz de confusão e amostra qualitativa;
- planejar uma análise de sensibilidade;
- separar incerteza amostral de viés de seleção;
- investigar lacunas por grupo sem atribuir causa automaticamente;
- priorizar ameaças e revisar conclusões.

---

# O percurso da unidade

| Etapa | Pergunta de auditoria |
|---|---|
| conceito → medida | o indicador representa o construto? |
| dados → resultado | escolhas e erros alteram a estimativa? |
| resultado → conclusão | a inferência resiste a alternativas? |
| conclusão → contexto | até onde ela pode ser transportada? |

Validar é percorrer esses elos e revisar o alcance quando algum deles enfraquece.

---

<!-- _class: exemplo -->

# Base fictícia de auditoria

- **Predições:** 240 casos; períodos antigo/recente e origens Capital/Interior.
- **Referência:** classes balanceadas, 205 casos claros e 35 ambíguos.
- **Sensibilidade:** cinco especificações com representação, semente e F1.
- **Casos qualitativos:** quatro erros com hipóteses de mecanismo.

Quedas no período antigo e no Interior foram inseridas deliberadamente. Os dados não
descrevem pessoas, grupos, contextos ou sistemas reais.

---

<!-- _class: exemplo -->

# Antes da teoria: 0,742 parece um bom resultado?

A especificação principal de um classificador fictício obteve:

> **F1 = 0,742**

Outra especificação, treinada no período antigo e testada no recente, obteve:

> **F1 = 0,648**

<p class="pergunta">Qual número representa o desempenho “verdadeiro”?</p>

---

# Os dois números respondem a condições diferentes

![w:1040 centralizada Cinco especificações produzem valores F1 entre 0,648 e 0,781, com menor resultado no teste temporal.](imagens/unidade_13/03_sensibilidade.svg)

A pergunta adequada não é qual valor esconder, mas quais condições cada resultado
representa e se a conclusão substantiva resiste a elas.

---

# Validade pertence ao argumento

![w:1070 centralizada Pergunta, medida, análise, contexto e conclusão formam uma cadeia em que cada elo pode introduzir uma ameaça.](../unidade_13/imagens/00_cadeia_validade.svg)

Um método ou conjunto de dados não recebe um selo universal de “válido”. Avaliamos
uma inferência específica, apoiada por evidências específicas.

---

<!-- _class: atividade -->

# U13-A01 · Localizar a ameaça

**Modalidade:** duplas · **Em aula:** 8 min
**Produto:** três ameaças e uma evidência para cada uma

Para “o classificador mostra que o discurso cresceu”, identifiquem ameaças de:

1. construto;
2. inferência dentro do estudo;
3. alcance fora do corpus.

[Guia e notebooks da unidade](../unidade_13/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U13-A01

| Dimensão de validade | Ameaça à alegação de que o discurso cresceu | Como investigar |
|---|---|---|
| Construto | Um termo pode captar só parte do discurso. | Leia concordâncias e compare com anotações humanas. |
| Interna | Mudaram a composição do corpus ou a qualidade do OCR. | Compare títulos em comum e audite as transcrições. |
| Externa | O acervo pode não representar outros jornais. | Verifique o padrão em fontes novas com cobertura explícita. |

---

<!-- _class: divisor -->

# 1 · O que exatamente está sendo validado?

## Construto, inferência e alcance

---

# Uma conclusão percorre vários elos

```text
conceito → indicador → dados → transformação → resultado → inferência
```

Exemplo:

```text
“presença de discurso X” → rótulo textual → jornais disponíveis
→ classificador → proporção anual → “o discurso cresceu”
```

Cada seta contém uma decisão contestável.

---

# Validade de construto: conceito e medida

Pergunte se o indicador representa o conceito pretendido.

**Exemplo:** uma palavra pode indicar um tema, mas também:

- ocorrer em outro sentido;
- aparecer em uma negação;
- omitir sinônimos históricos;
- variar entre gêneros;
- refletir erro de OCR.

Uma medida reproduzível ainda pode representar mal o construto. *(Messick, 1995)*

---

# Validade interna: alternativas à inferência

Mesmo que a medida seja adequada, o padrão pode resultar de:

- mudança na cobertura documental;
- composição diferente entre períodos;
- mudança de OCR ou anotação;
- variável confundidora;
- seleção dos casos;
- decisão analítica tomada após observar resultados.

O objetivo é examinar explicações rivais dentro do desenho.

---

# Validade externa: até onde a conclusão viaja?

Um resultado pode valer:

- para este acervo, mas não para outros;
- para jornais, mas não para cartas;
- para um período, mas não para outro;
- para a Capital, mas não para o Interior;
- para textos digitalizados com determinada qualidade.

Generalizar exige justificar semelhanças e diferenças entre contextos.

---

# Três perguntas cercam a mesma conclusão

![w:1040 centralizada Validade de construto, interna e externa fazem perguntas distintas sobre a mesma conclusão.](../unidade_13/imagens/01_tipos_validade.svg)

Elas não competem; apontam partes diferentes do argumento.

---

# Uma matriz liga ameaça a ação

| Alegação | Ameaça | Evidência | Efeito possível |
|---|---|---|---|
| “tema cresceu” | mudança de OCR | taxa de erro por ano | limitar período |
| “grupos diferem” | composição desigual | descrição estratificada | ajustar comparação |
| “modelo generaliza” | deriva temporal | teste fora do tempo | restringir alcance |

Uma lista genérica de limitações não altera o estudo.

---

<!-- _class: atividade -->

# U13-A02 · Cadeia de uma alegação

**Modalidade:** individual e revisão em dupla · **Em aula:** 10 min
**Produto:** cadeia completa e três ameaças priorizadas

Escolha uma conclusão do projeto e registre conceito, indicador, transformação,
resultado e inferência. O colega deverá tentar quebrar um elo e pedir evidência.

Use o notebook [Notebook da atividade](../unidade_13/01_validade_de_construto_interna_e_externa.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U13-A02

**Cadeia-modelo:** presença de um tema → proporção de jornais classificados → limpeza e anotação → contraste entre períodos → inferência sobre o recorte.

**Ameaças:** priorize mudança de significado, cobertura irregular e OCR desigual. Para cada uma, peça concordâncias, metadados de cobertura ou comparação de transcrições com fac-símiles.

---

<!-- _class: divisor -->

# 2 · Como avaliar sem esconder os casos?

## Baseline, métricas e leitura qualitativa

---

# Um baseline responde “melhor que o quê?”

Nesta base balanceada, um método que sempre prevê a classe 0 obtém:

- acurácia = 0,500;
- precisão, revocação e F1 da classe positiva = 0.

O baseline não é concorrente sofisticado. Ele mostra o que se obtém sem aprender a
identificar a classe positiva.

---

# O modelo supera o baseline na média

![w:1040 centralizada Barras comparam baseline de maioria e modelo em acurácia, precisão, revocação e F1.](imagens/unidade_13/01_baseline_modelo.svg)

O modelo fica próximo de 0,70 nas quatro métricas. Isso justifica investigar seus
erros — não declarar a análise encerrada.

---

# Acurácia conta decisões corretas

![bg right:43% contain A matriz mostra 84 verdadeiros negativos, 36 falsos positivos, 37 falsos negativos e 83 verdadeiros positivos.](imagens/unidade_13/02_matriz_confusao.svg)

$$
\text{Acurácia}=\frac{VP+VN}{n}
$$

**Em linguagem comum:** divida todos os acertos pelo total de casos.

**Exemplo:** $(83+84)/240=0{,}696$, ou **69,6%**.

---

# A mesma média contém 73 erros

![w:1010 centralizada A matriz de confusão evidencia 36 falsos positivos e 37 falsos negativos.](imagens/unidade_13/02_matriz_confusao.svg)

Falsos positivos e falsos negativos podem ter consequências substantivas distintas.
Leia ambos em seus documentos e contextos.

---

# Confiança alta não garante acerto

Na base fictícia:

- 73 de 240 casos estão errados;
- 20 erros têm confiança igual ou superior a 0,85.

Uma pontuação interna pode ajudar a ordenar revisão, mas precisa ser calibrada e
auditada. Não é probabilidade de verdade por definição.

---

# A amostra manual deve desafiar a média

Inclua deliberadamente:

- acertos e erros;
- falsos positivos e falsos negativos;
- confiança alta e baixa;
- casos claros e ambíguos;
- períodos e origens distintos;
- situações de maior dano.

Uma amostra apenas aleatória pode conter poucos casos raros importantes.

---

# Avaliação mista reúne perspectivas

![w:1040 centralizada Métrica, baseline, amostra de casos e interpretação se complementam em uma avaliação mista.](../unidade_13/imagens/02_avaliacao_mista.svg)

Quantificar mostra extensão; ler casos ajuda a formular o mecanismo que produz o erro.

---

<!-- _class: atividade -->

# U13-A03 · Amostra que desafia a média

**Modalidade:** trio — analista, leitor e crítico · **Em aula:** 12 min
**Produto:** baseline, amostra de 12 casos e hipóteses de erro

Comparem modelo e baseline; estratifiquem a amostra; agrupem erros por hipótese e
digam qual correção mudaria a interpretação do estudo.

Use o notebook [Notebook da atividade](../unidade_13/02_avaliacao_quantitativa_e_qualitativa.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U13-A03

**Referência:** acurácia **50,0%** para a regra fixa e **69,6%** para o modelo nos 240 casos.

**Amostra de 12:** leia quatro acertos, quatro falsos positivos e quatro falsos negativos, distribuídos por época, origem e confiança quando possível. Registre o critério de seleção.

**Hipótese e ação:** se textos com grafia antiga concentram erros, verifique as imagens e teste a revisão da normalização em dados separados.

---

<!-- _class: divisor -->

# 3 · O que permanece sob escolhas plausíveis?

## Robustez, sensibilidade e incerteza

---

# Robustez não significa resultado idêntico

Uma conclusão é mais robusta quando alternativas defensáveis preservam:

- direção;
- ordem entre grupos;
- magnitude substantivamente semelhante;
- decisão em relação a um limiar pré-definido.

Variação é esperada. A questão é se ela muda o argumento.

---

# Análise de sensibilidade varia decisões justificadas

![w:1030 centralizada Especificações alternativas produzem uma faixa de resultados a ser interpretada.](../unidade_13/imagens/03_robustez.svg)

Não inclua combinações arbitrárias apenas para gerar muitos resultados. Cada
especificação deve representar uma decisão metodológica plausível.

---

# Cinco especificações, uma faixa ampla

![w:1040 centralizada Valores F1 variam entre 0,648 no teste temporal e 0,781 quando casos ambíguos são retirados.](imagens/unidade_13/03_sensibilidade.svg)

Retirar casos ambíguos melhora a nota, mas também muda a população de interesse.
O teste temporal é mais difícil e mais informativo sobre generalização.

---

<!-- _class: exemplo -->

# Reamostrar a avaliação preserva o par de rótulos

A unidade do sorteio é o caso inteiro. O rótulo da referência e a previsão do modelo viajam juntos.

![centralizada w:1100 A, B, C e D incluem três acertos e um erro. Em uma reamostra A A B C todos os quatro itens são acertos. Em outra, A B D D, dois dos quatro são acertos.](imagens/unidade_13/06_bootstrap_pares.svg)

---

# Bootstrap reamostra os casos observados

![w:1040 centralizada Histograma de mil reamostragens mostra mediana 0,696 e intervalo percentil de 0,633 a 0,750.](imagens/unidade_13/04_bootstrap_acuracia.svg)

Aqui repetimos o sorteio 1.000 vezes com os 240 casos. O intervalo descreve essa variação amostral. Erro de anotação e seleção exigem verificações próprias.

---

# Incerteza tem várias fontes

| Fonte | Exemplo | Estratégia |
|---|---|---|
| amostragem | poucos casos observados | intervalo/reamostragem |
| medida | rótulo ambíguo | dupla anotação e adjudicação |
| modelo | semente e representação | sensibilidade |
| contexto | período recente | teste externo/temporal |
| decisão | limiar de uso | análise de consequências |

Um único intervalo não resume todas elas.

---

# Bootstrap não corrige seleção

Se o corpus contém apenas documentos preservados e digitalizados, reamostrar suas
linhas continua reamostrando a mesma seleção.

Ele pode quantificar:

- variação entre amostras semelhantes às observadas.

Ele não pode, sozinho:

- recuperar documentos ausentes;
- corrigir cobertura desigual;
- garantir transporte para outro contexto.

---

# “Inconclusivo” pode ser a conclusão correta

Relate resultado inconclusivo quando:

- a direção muda entre especificações;
- a faixa atravessa o limiar decisório;
- o teste relevante tem poucos casos;
- o desenho não distingue explicações rivais;
- a medida não representa bem o construto.

Incerteza explícita é mais informativa que certeza fabricada.

---

<!-- _class: atividade -->

# U13-A04 · O que permanece?

**Modalidade:** dupla — posição favorável e posição cética · **Em aula:** 12 min
**Produto:** conclusão robusta e conclusão forte demais

Ordenem as especificações, definam um limiar, interpretem o bootstrap e indiquem
qual afirmação resiste e qual excede a evidência.

Use o notebook [Notebook da atividade](../unidade_13/03_robustez_incerteza_e_sensibilidade.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U13-A04

| Especificação | F1 |
|---|---:|
| Teste temporal | 0,648 |
| Outra semente | 0,713 |
| Sem bigramas | 0,721 |
| Principal | 0,742 |
| Sem casos ambíguos | 0,781 |

Com limiar de 0,75, apenas o recorte sem casos ambíguos passa. O bootstrap de **acurácia** (0,633–0,750) resume reamostragens dos casos observados. A generalização temporal exige outra avaliação.

---

<!-- _class: divisor -->

# 4 · Onde o viés entra?

## Amostra, corpus, algoritmo e mudança de contexto

---

# Viés pode surgir em toda a cadeia

![w:1040 centralizada Seleção, representação, algoritmo e uso formam uma cadeia de possíveis vieses e danos.](../unidade_13/imagens/04_vieses.svg)

Concentrar toda a crítica no algoritmo deixa invisíveis decisões anteriores e
consequências posteriores.

---

# Período e origem têm resultados diferentes

![w:1040 centralizada Barras mostram F1 menor no período antigo que no recente e menor no Interior que na Capital.](imagens/unidade_13/05_metricas_contexto.svg)

Mostre sempre o tamanho dos grupos: antigo e recente têm 120 casos cada; Capital
tem 160, Interior tem 80.

---

# Lacuna é diferença, não explicação

![bg right:43% contain Barras apresentam F1 0,713 na Capital e 0,659 no Interior, com tamanhos de grupo distintos.](imagens/unidade_13/05_metricas_contexto.svg)

$$
\Delta_{F1}=F1_{Capital}-F1_{Interior}
$$

**Em linguagem comum:** subtraia o desempenho dos dois contextos.

**Exemplo:** $0{,}713-0{,}659=0{,}054$ — cerca de 5,4 pontos.

---

# Preserve mecanismos rivais

A lacuna por origem pode resultar de:

- cobertura menor no Interior;
- grafia ou gênero diferentes;
- qualidade desigual do OCR;
- protocolo de anotação inadequado;
- diferença substantiva no fenômeno;
- acaso amostral.

Cada hipótese pede um teste diferente.

---

<!-- _class: exemplo -->

# História · Mudou o vocabulário ou a coleção?

No acervo fictício, a frequência de **moradia** muda conforme os jornais comparados.

| Recorte | Primeiro período | Segundo período |
|---|---:|---:|
| Toda a coleção | 37,7 | 56,2 |
| Só jornais presentes nos dois períodos | 37,7 | 17,5 |

Valores por mil palavras. **Tarefa:** escreva uma conclusão que explique a inversão e indique quais textos conferiria.

[Caso completo](../livro/capitulos/15-aplicacoes/capitulo.qmd#aplicacao-historia) · [Textos do exercício](../livro/capitulos/15-aplicacoes/dados/historia.csv)

---

<!-- _class: gabarito -->

# Gabarito · Leitura do caso

| Recorte | Primeiro período | Segundo período | Mudança |
|---|---:|---:|---|
| Coleção toda | 37,7 | 56,2 | Aumento |
| Jornais presentes nos dois períodos | 37,7 | 17,5 | Queda |

A unidade é ocorrências de “moradia” por mil palavras. A direção depende da composição. Abra J09 e J10 para conferir o período posterior e J05 para comparar o sentido em contexto.

---

<!-- _class: atividade -->

# U13-A05 · Diferença, mecanismo e mitigação

**Modalidade:** trios · **Em aula:** 12 min
**Produto:** lacuna quantificada, três mecanismos e respectivos testes

Escolham período ou origem, leiam casos e preservem ao menos duas explicações
rivais. Para cada uma, proponham evidência e ação coerente.

Use o notebook [Notebook da atividade](../unidade_13/04_vieses_e_mudanca_de_contexto.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U13-A05

**Diferença observada:** F1 de 0,713 na Capital e 0,659 no Interior. Distância de 0,054.

| Hipótese | Teste | Ação se houver evidência |
|---|---|---|
| Cobertura desigual | Compare gêneros e períodos por origem. | Amplie ou restrinja o recorte explicitamente. |
| OCR desigual | Confira páginas e transcrições dos erros. | Revise o OCR e reavalie os mesmos casos. |
| Guia ambíguo | Faça dupla anotação dos casos difíceis. | Revise os critérios e documente a adjudicação. |

Informe o tamanho dos grupos e a incerteza ao relatar a diferença.

---

<!-- _class: divisor -->

# 5 · Oficina

## Validade, limitações e ameaças

---

# Produto: uma seção que altera conclusões

![w:1060 centralizada Alegação, ameaça, evidência, impacto e ação estruturam uma seção de validade aplicada.](../unidade_13/imagens/05_entrega.svg)

A seção não é um ritual no final do texto. Ela redefine alcance, linguagem e próximos
testes do relatório-notebook.

---

<!-- _class: atividade -->

# U13-A06 · Incremento cumulativo

**Modalidade:** projeto individual ou grupo do projeto · **Em aula:** 40 min
**Produto:** seção priorizada de validade e limitações

Para cada ameaça, registre evidência, probabilidade, impacto, ação e efeito na
conclusão. Atualize o mesmo relatório-notebook.

[Guia e notebooks da unidade](../unidade_13/README.md)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U13-A06

**Exemplo de entrega.**

**Ameaça prioritária:** o modelo perde desempenho no teste temporal. O impacto é alto se a aplicação usar jornais futuros.

**Evidência e ação:** compare F1 por período, leia erros e repita o teste com documentos e vocabulários reservados. Registre a probabilidade e o impacto de cada ameaça.

**Conclusão revisada:** os resultados descrevem o recorte avaliado. Restrinja o uso a condições verificadas antes de propor expansão.

---

# Retorno ao exemplo inicial

![w:1010 centralizada A especificação principal tem F1 0,742, mas o teste temporal cai para 0,648.](imagens/unidade_13/03_sensibilidade.svg)

Não existe um único número descontextualizado. Existe uma conclusão sobre tarefa,
amostra, medida e contexto — e ela enfraquece quando o uso exige transporte temporal.

---

<!-- _class: atividade -->

# Saída · Uma conclusão que mudou

**Modalidade:** individual · **Tempo:** 5 minutos  
**Produto:** antes e depois da auditoria

Escreva:

1. a formulação original de uma conclusão;
2. a ameaça mais importante;
3. a evidência que falta;
4. a nova formulação com alcance proporcional.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Eu afirmava que o classificador funcionaria em jornais de qualquer época. A queda do F1 no teste temporal limita essa leitura. Preciso de outros jornais e gêneros fora do treino. Agora descrevo o desempenho nas coleções e períodos avaliados.”

---

# Referências — 1/2

- MESSICK, S. Validity of Psychological Assessment. *American Psychologist*,
  50(9), p. 741–749, 1995. <https://doi.org/10.1037/0003-066X.50.9.741>
- SHADISH, W. R.; COOK, T. D.; CAMPBELL, D. T. *Experimental and
  Quasi-Experimental Designs for Generalized Causal Inference*. Houghton
  Mifflin, 2002.
- GRIMMER, J.; STEWART, B. M. Text as Data. *Political Analysis*, 21(3),
  p. 267–297, 2013. <https://doi.org/10.1093/pan/mps028>

---

# Referências — 2/2

- SALGANIK, M. J. *Bit by Bit: Social Research in the Digital Age*. Princeton
  University Press, 2018. <https://www.bitbybitbook.com/>
- SURESH, H.; GUTTAG, J. A Framework for Understanding Sources of Harm
  throughout the Machine Learning Life Cycle. *EAAMO*, 2021.
  <https://doi.org/10.1145/3465416.3483305>
- SIMMONS, J. P.; NELSON, L. D.; SIMONSOHN, U. False-Positive Psychology.
  *Psychological Science*, 22(11), p. 1359–1366, 2011.
  <https://doi.org/10.1177/0956797611417632>
- Todos os dados da apresentação são **inteiramente fictícios**.
