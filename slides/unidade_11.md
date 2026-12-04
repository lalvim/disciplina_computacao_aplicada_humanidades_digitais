---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 11"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 11

## Tempo e espaço

**Problema orientador:** como visualizar transformações temporais e distribuições espaciais sem naturalizar períodos, denominadores e fronteiras?

[Capítulo no livro](../livro/capitulos/11-tempo-espaco/capitulo.qmd) · [Guia e notebooks](../unidade_11/README.md)

---

# Agenda

1. Distinguir contagem, taxa e crescimento
2. Comparar tendência, médias móveis e rupturas
3. Acompanhar palavras e temas no tempo
4. Ler mapas com denominadores explícitos
5. Discutir falácia ecológica e MAUP
6. Integrar um percurso ao projeto cumulativo

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- definir a unidade temporal ou territorial analisada;
- calcular e interpretar taxa e crescimento;
- explicar o efeito da janela de uma média móvel;
- marcar rupturas de cobertura ou definição;
- normalizar contagens textuais pelo tamanho do corpus;
- comparar contagens, taxas brutas e taxas padronizadas;
- reconhecer falácia ecológica e MAUP;
- produzir visualização autônoma, sensibilidade e limites.

---

# O percurso da unidade

![w:1080 centralizada Unidades e denominadores orientam a visualização, que conduz à interpretação crítica e aos limites.](../unidade_11/imagens/00_percurso_tempo_espaco.svg)

Comparabilidade vem antes de interpretação.

---

<!-- _class: exemplo -->

# Séries fictícias usadas na unidade

- [`serie_cultural.csv`](../unidade_11/dados/serie_cultural.csv): 61 anos, de 1960 a 2020, com população, eventos e taxa.
- Em 1990, muda a regra do que entra na contagem de eventos. O cadastro fictício passa do critério A para o B.
- [`termos_por_ano.csv`](../unidade_11/dados/termos_por_ano.csv): documentos e menções de “patrimônio” e “digital”.
- **Finalidade:** estudar crescimento, janelas, rupturas e normalização textual.

As curvas foram construídas para ensino e não descrevem transformação cultural real.

---

<!-- _class: exemplo -->

# Como são os arquivos temporais?

<div class="duas-colunas">

<div>

### [`serie_cultural.csv`](../unidade_11/dados/serie_cultural.csv)

| ano | população | eventos | taxa_100mil | definição |
|---:|---:|---:|---:|---|
| 1960 | 42.000 | 13 | 30,95 | registro A |
| 1961 | 42.756 | 22 | 51,45 | registro A |
| 1962 | 43.526 | 22 | 50,54 | registro A |

Cada linha representa um ano da série.

</div>

<div>

### [`termos_por_ano.csv`](../unidade_11/dados/termos_por_ano.csv)

| ano | documentos | menções patrimônio | menções digital |
|---:|---:|---:|---:|
| 1960 | 80 | 12 | 0 |
| 1961 | 81 | 10 | 0 |
| 1962 | 82 | 11 | 0 |

Cada linha agrega o corpus documental de um ano.

</div>

</div>

---

# Geografia fictícia usada nos mapas

- **Arquivo:** [`territorios.csv`](../unidade_11/dados/territorios.csv).
- **Unidade de observação:** 16 territórios organizados em grade abstrata 4 × 4.
- **Campos:** população, composição etária, ocorrências e equipamentos.
- **Finalidade:** comparar contagem, taxa, padronização e agregações alternativas.
- **Limite:** códigos e posições não correspondem a nenhum território real.

As diferenças espaciais foram inseridas para discutir denominadores, falácia
ecológica e MAUP.

---

<!-- _class: exemplo -->

# Como é o arquivo espacial?

### [`territorios.csv`](../unidade_11/dados/territorios.csv)

| código | território | x | y | população | ocorrências | equipamentos |
|---|---|---:|---:|---:|---:|---:|
| T01 | Território Fictício 01 | 0 | 0 | 8.283 | 22 | 1 |
| T02 | Território Fictício 02 | 1 | 0 | 12.882 | 29 | 2 |
| T03 | Território Fictício 03 | 2 | 0 | 15.282 | 38 | 3 |

Cada linha representa um território. As coordenadas `x` e `y` apenas posicionam a
grade abstrata; não são longitude e latitude.

---

<!-- _class: exemplo -->

# Antes da teoria: houve uma transformação em 1990?

| Ano | Critério do cadastro | Eventos registrados | População | Taxa por 100 mil |
|---:|---|---:|---:|---:|
| 1989 | A | 35 | 70.459 | 49,67 |
| 1990 | B | 41 | 71.727 | 57,16 |
| 1991 | B | 48 | 73.018 | 65,74 |

O critério B passou a contar atividades que ficavam fora pelo critério A. **Imagine** que oficinas já realizadas passassem a entrar no cadastro. A contagem subiria mesmo com a mesma programação.

<p class="pergunta">A curva mostra mudança cultural, mudança de registro ou ambas?</p>

---

# A ruptura aparece nas duas medidas

![w:1040 centralizada Contagem e taxa aumentam perto de 1990, quando a definição do registro foi ampliada.](imagens/unidade_11/01_contagem_taxa_ruptura.svg)

O gráfico torna o salto visível. Os metadados impedem atribuí-lo imediatamente a
uma causa substantiva.

---

<!-- _class: atividade -->

# U11-A01 · Coluna ou construção?

**Modalidade:** duplas · **Em aula:** 8 min
**Produto:** afirmação reescrita de modo testável

Para “eventos aumentaram após 1990”, identifiquem:

1. unidade temporal;
2. denominador;
3. cobertura documental;
4. ruptura de definição;
5. duas periodizações plausíveis.

[Guia e notebooks da unidade](../unidade_11/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U11-A01

**Formulação-modelo:** “Na série fictícia anual de 1960 a 2020, o número de eventos registrados por 100 mil habitantes aumenta em torno de 1990.”

Confira a cobertura ano a ano e a ampliação da definição em 1990. Compare períodos antes e depois da mudança e, se houver registros suficientes, recalcule toda a série sob um critério comum.

---

<!-- _class: divisor -->

# 1 · Que mudança está sendo medida?

## Contagem, taxa e crescimento

---

# Três medidas respondem a três perguntas

| Medida | Pergunta | Comparação |
|---|---|---|
| contagem | quantos eventos foram registrados? | volume observado |
| taxa | quantos em relação à população exposta? | grupos de tamanhos distintos |
| crescimento | quanto mudou em relação ao período anterior? | ritmo da série |

Nenhuma delas corrige automaticamente uma mudança de definição.

---

# O denominador muda a pergunta

![w:1020 centralizada Eventos são relacionados à população para produzir uma taxa comparável que ainda exige interpretação.](../unidade_11/imagens/01_taxas.svg)

Uma contagem maior pode resultar de população maior, cobertura maior ou fenômeno
mais frequente.

---

# Taxa: ocorrências em relação à exposição

![bg right:43% contain Os painéis contrastam contagem e taxa e marcam a ruptura de definição em 1990.](imagens/unidade_11/01_contagem_taxa_ruptura.svg)

$$
r_t=\frac{y_t}{N_t}\times 100\,000
$$

**Em linguagem comum:** divida os eventos pela população do ano e expresse o
resultado por 100 mil habitantes.

**Exemplo de 1990:** $(41/71.727)\times100.000=57{,}16$.

---

# Crescimento compara dois momentos

![bg right:43% contain A curva de contagens mostra a passagem de 35 eventos em 1989 para 41 em 1990.](imagens/unidade_11/01_contagem_taxa_ruptura.svg)

$$
g_t=\frac{y_t-y_{t-1}}{y_{t-1}}\times100
$$

**Em linguagem comum:** compare a diferença com o valor do ano anterior.

**Exemplo:** $(41-35)/35\times100=17{,}14\%$ em 1990.

---

# Datas exigem precisão declarada

| Valor disponível | Representação prudente |
|---|---|
| 12/03/1901 | dia conhecido |
| março de 1901 | mês conhecido; dia ausente |
| 1901 | ano conhecido |
| cerca de 1900 | intervalo ou aproximação |
| sem data | ausente, não zero |

Inventar dia ou mês para completar o formato cria falsa precisão.

---

# O ano pode representar tempos diferentes

Para um jornal de 1901 que narra um evento de 1898:

- tempo do documento = 1901;
- tempo do acontecimento = 1898;
- tempo da digitalização = outro momento;
- tempo de entrada no corpus = ainda outro.

Escolha a coluna segundo a pergunta e preserve as demais quando relevantes.

---

<!-- _class: atividade -->

# U11-A02 · Três leituras da mudança

**Modalidade:** cálculo individual e crítica em dupla · **Em aula:** 10 min
**Produto:** leitura de contagem, taxa, crescimento e ruptura

Escolha dois anos, interprete as três medidas e investigue 1990 no arquivo de
proveniência. Diga qual conclusão deixa de ser defensável após ler os metadados.

Use o notebook [Notebook da atividade](../unidade_11/01_datas_taxas_e_series.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U11-A02

| Medida | 1989 | 1990 | Mudança |
|---|---:|---:|---:|
| Eventos registrados | 35 | 41 | +6 |
| Taxa por 100 mil habitantes | 49,67 | 57,16 | +7,49 |
| Crescimento da contagem em relação a 1989 | Base | +17,1% | (41 − 35) ÷ 35 |

A simulação acrescenta **12 registros por ano** a partir de 1990 para representar a regra B. Com a regra A, a comparação seria de **35 para 29**. Com a troca de regra, o gráfico mostra **35 para 41**.

---

<!-- _class: divisor -->

# 2 · O que a suavização revela — e apaga?

## Tendência, janelas e rupturas

---

<!-- _class: exemplo -->

# Deslize a janela sem trocar os dados

Marque três anos vizinhos de cada vez. O valor da média vai para o ano do meio.

![centralizada w:1100 A primeira janela cobre 1988, 1989 e 1990 e produz 50,06 em 1989. A janela seguinte cobre 1989, 1990 e 1991 e produz 57,52 em 1990.](imagens/unidade_11/05_media_movel_passos.svg)

---

# Média móvel centrada de três anos

![bg right:43% contain Curvas com janelas de três e nove anos mostram níveis diferentes de suavização.](imagens/unidade_11/02_medias_moveis.svg)

$$
\operatorname{MM}_3(t)=\frac{r_{t-1}+r_t+r_{t+1}}{3}
$$

**Em linguagem comum:** substitua o ano pela média dele com seus dois vizinhos.

**Exemplo de 1990:** $(49{,}67+57{,}16+65{,}74)/3=57{,}52$.

---

# Janelas 3 e 9 contam histórias distintas

![w:1040 centralizada A média de três anos preserva mais oscilações; a de nove anos produz curva mais suave e perde mais valores nas bordas.](imagens/unidade_11/02_medias_moveis.svg)

A janela 9 incorpora quatro anos anteriores e quatro posteriores. Perto de 1990,
ela também mistura as duas definições administrativas.

---

# As bordas têm valores ausentes por construção

Uma média móvel centrada de nove anos exige:

- quatro anos anteriores;
- o ano central;
- quatro anos posteriores.

Assim, os quatro primeiros e quatro últimos anos não têm janela completa.

Não os converta em zero: zero seria uma observação, não ausência de cálculo.

---

# Uma linha de ruptura muda a leitura

Sem a marca de 1990, a curva sugere aceleração seguida de acomodação.

Com os metadados, surgem alternativas:

- restringir a série à definição comum;
- apresentar séries separadas;
- modelar um nível diferente após a ruptura;
- declarar incomparabilidade.

---

<!-- _class: atividade -->

# U11-A03 · Janela e definição

**Modalidade:** trios com posições distintas · **Em aula:** 10 min
**Produto:** comparação de janelas e decisão sobre 1990

Comparem janelas 3 e 9. Descrevam o que cada uma apaga. Proponham duas formas de
tratar a ruptura, defendam opções diferentes e registrem a divergência.

Use o notebook [Notebook da atividade](../unidade_11/02_tendencias_medias_moveis_e_rupturas.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U11-A03

| Janela centrada | O que mostra | Anos sem média em cada borda |
|---|---|---:|
| 3 anos | Conserva mais oscilações locais. | 1 |
| 9 anos | Alisa mais picos e variações breves. | 4 |

**Duas soluções para 1990:** calcule as médias separadamente dos dois lados da ruptura ou reconstrua a série com um critério comum. Se faltarem dados para a segunda opção, mantenha a ruptura visível.

---

<!-- _class: divisor -->

# 3 · Palavras e temas no tempo

## Normalização e retorno aos textos

---

# Da contagem do termo à taxa

![w:1030 centralizada Em cada período, dividimos as menções ao termo pelo número de documentos e expressamos o resultado por 100 documentos.](../unidade_11/imagens/03_tempo_textual.svg)

Em 2020, a base registra **80 documentos** e **7 ocorrências de “digital”**. Cada documento conta uma vez no total de 80. Se uma notícia usa “digital” duas vezes, ela contribui com duas menções.

---

# Normalize pela oportunidade de ocorrência

![bg right:43% contain Curvas mostram menções normalizadas de patrimônio e digital por cem documentos.](imagens/unidade_11/03_termos_no_tempo.svg)

$$
r_{w,t}=\frac{m_{w,t}}{D_t}\times100
$$

**Em linguagem comum:** divida as menções da palavra pelo número de documentos.

**Exemplo:** em 2020, “digital” aparece 7 vezes em 80 documentos:
$7/80\times100=8{,}75$ menções por 100 documentos.

---

# As curvas sugerem perguntas, não causas

![w:1040 centralizada A curva de patrimônio cresce gradualmente e a de digital aparece sobretudo nos anos recentes.](imagens/unidade_11/03_termos_no_tempo.svg)

“Digital” pode crescer por fenômeno histórico, novo vocabulário, mudança de corpus,
OCR ou combinação desses processos.

---

# Leia concordâncias em anos contrastantes

Para um ano baixo e um ano alto, examine:

- frase e parágrafo ao redor do termo;
- gênero documental;
- autoria e instituição produtora;
- sentido empregado;
- erros de OCR;
- documentos repetidos ou excepcionalmente longos.

A curva escolhe casos para leitura; não a substitui.

---

<!-- _class: exemplo -->

# Turismo · Quando o Museu precisa de mais pessoal?

Dois atrativos fictícios, **Mirante** e **Museu**, registram visitas em 2024. O total regional é a soma das visitas aos dois. Janeiro fica fora das três séries porque falta o registro do Museu.

| Visitas médias por mês | Fev. e dez. (2 meses) | Mar. a nov. (9 meses) |
|---|---:|---:|
| Mirante | 171,0 | 86,8 |
| Museu | 44,0 | 50,0 |
| **Total regional** | **215,0** | **136,8** |

O Museu recebeu 42 visitas em fevereiro e 46 em dezembro. A média é **(42 + 46) ÷ 2 = 44 visitas por mês**.

**Decida:** em qual conjunto de meses o Museu recebeu mais visitas por mês? O total regional aponta para a mesma escolha?

[Caso completo](../livro/capitulos/15-aplicacoes/capitulo.qmd#aplicacao-turismo) · [Registros de visitação](../livro/capitulos/15-aplicacoes/dados/turismo.csv)

---

<!-- _class: gabarito -->

# Gabarito · Leitura do caso

| Série | Fev. e dez. (visitas/mês) | Mar. a nov. (visitas/mês) | Quando a média é maior? |
|---|---:|---:|---|
| Mirante | 171,0 | 86,8 | Fevereiro e dezembro |
| Museu | 44,0 | 50,0 | Março a novembro |
| Total regional | 215,0 | 136,8 | Fevereiro e dezembro |

O aumento das visitas ao **Mirante** em fevereiro e dezembro compensa a queda no Museu e eleva o total regional. Para planejar a equipe do **Museu**, use a série do próprio Museu e confira a distribuição das visitas por dia antes de definir a escala.

---

<!-- _class: atividade -->

# U11-A04 · Curva e corpus

**Modalidade:** duplas alternando gráfico e metadados · **Em aula:** 10 min
**Produto:** duas explicações rivais e casos para leitura

Escolham uma curva, identifiquem denominador e bordas sem média, leiam anos
extremos e formulem duas explicações que exigem evidências diferentes.

Use o notebook [Notebook da atividade](../unidade_11/03_temas_e_palavras_no_tempo.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U11-A04

**Exemplo:** patrimônio por 100 documentos, com média móvel de cinco anos. Faltam dois valores em cada borda da série.

| Hipótese | Evidência para testar |
|---|---|
| Mudança no uso do termo | Releia concordâncias em anos contrastantes e compare os sentidos. |
| Mudança no corpus ou no processamento | Compare volumes, gêneros, cobertura e qualidade do OCR entre os anos. |

---

<!-- _class: divisor -->

# 4 · O que um mapa permite afirmar?

## Taxas, padronização e unidades geográficas

---

# O que cada quadrado do mapa representa?

**T significa território.** Cada quadrado representa uma das 16 áreas fictícias. T01 é o Território 01, no canto inferior esquerdo, e T16 é o Território 16, no canto superior direito.

| Linha da grade | Coluna 1 | Coluna 2 | Coluna 3 | Coluna 4 |
|---|:---:|:---:|:---:|:---:|
| Superior | T13 | T14 | T15 | T16 |
| | T09 | T10 | T11 | T12 |
| | T05 | T06 | T07 | T08 |
| Inferior | T01 | T02 | T03 | T04 |

Imagine que as ocorrências simuladas sejam registros de participação em atividades culturais. Em qual território há mais registros? E em qual eles são mais frequentes em relação à população?

[Veja o cadastro dos 16 territórios](../unidade_11/dados/territorios.csv)

---

# Contagem e taxa destacam territórios diferentes

![w:1040 centralizada Duas grades mostram que T16 lidera em contagem enquanto T13 lidera em taxa por cem mil.](imagens/unidade_11/04_contagem_e_taxa_espacial.svg)

Abaixo de cada código, leia o **número de ocorrências** à esquerda e a **taxa por 100 mil habitantes** à direita. T16 lidera em contagem (86) e T13 lidera em taxa (344).

---

# Um mapa coroplético pede valores comparáveis

Em um mapa que colore áreas, prefira:

- taxas, proporções ou médias adequadas;
- legenda com unidade e intervalo;
- mesma definição em todas as áreas;
- indicação de dados ausentes;
- alerta para denominadores pequenos.

Contagem bruta tende a refletir também o tamanho da população.

---

# Taxas pequenas podem oscilar muito

Se uma área com 1.000 habitantes passa de 1 para 2 ocorrências:

- a contagem aumenta apenas uma unidade;
- a taxa dobra de 100 para 200 por 100 mil.

A instabilidade não torna a observação falsa, mas exige mostrar contagem e
denominador junto da taxa.

---

<!-- _class: exemplo -->

# Compare os territórios com os mesmos pesos

T01 e T10 têm proporções etárias diferentes. Na comparação padronizada, cada território mantém suas taxas por faixa, e os dois usam os pesos da direita.

![centralizada w:1100 Nas barras da esquerda, T01 tem cerca de 92% de pessoas com menos de 60 anos e T10 cerca de 85%. Nas barras da direita, os dois territórios são comparados com pesos de 70% e 30%.](imagens/unidade_11/06_composicao_etaria_passos.svg)

---

# Padronização direta · A mesma composição etária

Territórios têm proporções diferentes de pessoas por idade. Para comparar suas taxas, usamos a mesma composição de referência para todos: **70% com menos de 60 anos e 30% com 60 anos ou mais**.

| Faixa em T01 | Ocorrências ÷ habitantes | Taxa por 100 mil | Peso de referência |
|---|---:|---:|---:|
| Menos de 60 anos | 16 ÷ 7.620 | ≈ 210,0 | 70% (0,7) |
| 60 anos ou mais | 6 ÷ 663 | ≈ 905,0 | 30% (0,3) |

**Taxa padronizada de T01:** 0,7 × 210,0 + 0,3 × 905,0 ≈ **418,5 por 100 mil**.

O resultado responde à pergunta: qual seria a taxa de T01 se ele tivesse essa composição etária, mantendo a taxa observada em cada faixa?

---

# Falácia ecológica troca o nível da afirmação

Se territórios com mais equipamentos têm taxas maiores, não podemos concluir que:

> indivíduos que usam equipamentos têm mais ocorrências.

O dado territorial descreve áreas. Uma afirmação individual exige dados e desenho
de pesquisa no nível individual.

*(Robinson, 1950)*

---

<!-- _class: exemplo -->

# Geografia Política · Se a fronteira mudar, o resultado muda?

![centralizada w:930 Mapas dos mesmos seis municípios com duas divisões regionais](../livro/capitulos/15-aplicacoes/imagens/mapas-eleitorais.png)

Os mesmos votos dão **2,08 p.p.** de diferença entre Oeste e Leste e **15,91 p.p.** entre Norte e Sul. Que recorte responde à pergunta da pesquisa?

[Caso e dados eleitorais fictícios](../livro/capitulos/15-aplicacoes/capitulo.qmd#aplicacao-geografia-politica)

---

<!-- _class: atividade -->

# U11-A05 · Dois mapas, duas histórias

**Modalidade:** trios — cartógrafo, demógrafo e crítico · **Em aula:** 10 min
**Produto:** comparação de dois territórios e conclusão revisada

Comparem contagem e taxa, expliquem por que T16 e T13 trocam a liderança e
reagrupem mentalmente a grade. Redijam uma conclusão sem falácia ecológica.

Use o notebook [Notebook da atividade](../unidade_11/04_distribuicao_espacial_e_taxas.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U11-A05

| Território | Ocorrências | População | Taxa por 100 mil habitantes |
|---|---:|---:|---:|
| T16 | **86** | 26.404 | 326 |
| T13 | 55 | 15.980 | **344** |

T16 lidera em contagem. T13 tem menos ocorrências, mas população menor. Ao reagrupar territórios, some ocorrências e populações antes de calcular a taxa. A conclusão se refere aos territórios agregados.

---

<!-- _class: divisor -->

# 5 · Oficina

## Transformação temporal ou distribuição espacial

---

# Produto: seção no mesmo relatório-notebook

Inclua:

1. pergunta e unidade analítica;
2. cobertura, definição e denominador;
3. transformação reproduzível;
4. visualização autônoma;
5. comparação de uma decisão plausível;
6. casos ou fontes inspecionados;
7. conclusão com limites.

---

<!-- _class: atividade -->

# U11-A06 · Incremento cumulativo

**Modalidade:** projeto individual ou grupo do projeto · **Em aula:** 40 min
**Produto:** seção temporal, espacial ou não adoção fundamentada

Atualize o mesmo relatório-notebook. Inclua decisões, figura, sensibilidade,
casos e limites; mantenha a ligação com problema e corpus das unidades anteriores.

[Guia e notebooks da unidade](../unidade_11/README.md)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U11-A06

**Exemplo de entrega.**

**Entrega-modelo:** acompanhar menções a moradia por 100 edições disponíveis, mantendo clara a cobertura de cada período. Mostrar a série bruta e uma janela de cinco anos.

**Sensibilidade:** variar janela e composição dos jornais e abrir anos de pico e de queda.

**Limite:** a série descreve o acervo. Uma mudança de catalogação pede recálculo ou interpretação separada dos segmentos.

---

# Checklist de interpretação espacial

- [ ] qual versão da fronteira foi usada?
- [ ] o código territorial integra corretamente as tabelas?
- [ ] contagem e população acompanham a taxa?
- [ ] denominadores pequenos estão sinalizados?
- [ ] outra agregação foi considerada?
- [ ] a conclusão permanece no nível territorial?
- [ ] riscos éticos e de exposição foram avaliados?

---

# Retorno ao exemplo inicial

![w:1010 centralizada A série de contagem e taxa mostra uma elevação perto de 1990 marcada por mudança de definição.](imagens/unidade_11/01_contagem_taxa_ruptura.svg)

Podemos descrever a elevação registrada e comparar alternativas. Não podemos
separar sua causa cultural da causa administrativa apenas com esta série.

---

<!-- _class: atividade -->

# Saída · O que permaneceu comparável?

**Modalidade:** individual · **Tempo:** 5 minutos  
**Produto:** uma afirmação e sua condição

Escreva:

1. uma transformação temporal ou distribuição espacial observada;
2. o denominador usado;
3. a decisão de recorte que mais altera a leitura;
4. o limite que deve acompanhar a afirmação.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Os 41 eventos de 1990 equivalem a 57,16 por 100 mil habitantes. O recorte mais importante é a definição administrativa de evento, alterada naquele ano. Sob definições diferentes, a comparação descreve o registro, com alcance limitado.”

---

# Referências — 1/2

- HYNDMAN, R. J.; ATHANASOPOULOS, G. *Forecasting: Principles and Practice*.
  3. ed. OTexts, 2021. <https://otexts.com/fpp3/>
- ROBINSON, W. S. Ecological Correlations and the Behavior of Individuals.
  *American Sociological Review*, 15(3), p. 351–357, 1950.
- OPENSHAW, S. *The Modifiable Areal Unit Problem*. Norwich: Geo Books, 1984.

---

# Referências — 2/2

- CLIFF, A. D.; ORD, J. K. *Spatial Processes: Models & Applications*.
  London: Pion, 1981.
- GREGORY, I. N.; GEDDES, A. *Toward Spatial Humanities: Historical GIS and
  Spatial History*. Indiana University Press, 2014.
- MONMONIER, M. *How to Lie with Maps*. 3. ed. University of Chicago Press, 2018.
- Dados temporais e espaciais desta apresentação são **inteiramente fictícios**.
  A grade 4 × 4 não corresponde a nenhum território real.
