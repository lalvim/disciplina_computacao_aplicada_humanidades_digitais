---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 9"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 9

## Agrupamentos e temas

**Problema orientador:** como explorar padrões sem transformar resultados algorítmicos em grupos naturais ou temas autoevidentes?

[Capítulo no livro](../livro/capitulos/09-agrupamentos/capitulo.qmd) · [Guia e notebooks](../unidade_09/README.md)

---

# Agenda

1. Definir semelhança, escala e distância
2. Compreender K-means e escolher soluções plausíveis
3. Ler hierarquia, perfis e estabilidade
4. Agrupar documentos por vocabulário
5. Interpretar tópicos como misturas probabilísticas
6. Integrar uma exploração prudente ao projeto

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- explicar por que escala e representação mudam vizinhanças;
- interpretar distância euclidiana e padronização;
- comparar inércia e silhueta sem procurar um número mágico;
- ler um dendrograma como sequência de fusões;
- caracterizar grupos por perfis e casos;
- distinguir cluster textual de tópico;
- tratar nomes e padrões como hipóteses revisáveis.

---

# O percurso da unidade

![w:1080 centralizada O percurso liga representação, distância, agrupamento, caracterização, estabilidade, casos e interpretação.](../unidade_09/imagens/00_percurso_descoberta.svg)

Descobrir, nesta unidade, significa organizar uma hipótese para retornar às fontes.

---

<!-- _class: exemplo -->

# Base fictícia de instituições

- **Unidade de observação:** 120 instituições simuladas, 24 por região.
- **Variáveis:** acervo, eventos anuais, público e orçamento.
- **Estrutura didática:** três perfis deliberadamente separados, com variação interna.
- **Finalidade:** comparar escala, distância, K-means, hierarquia e estabilidade.

Os grupos foram construídos para ensino e não representam tipos naturais de
instituição cultural.

---

# Corpus textual fictício da unidade

- **Unidade de observação:** 180 documentos simulados em três períodos.
- **Conteúdo:** vocabulários associados a educação, saúde e cultura, com mistura.
- **Finalidade:** comparar agrupamento por TF-IDF e tópicos probabilísticos.
- **Ligação entre bases:** os documentos não são registros das 120 instituições.

Clusters, tópicos e evolução temporal são resultados didáticos; não descrevem
discursos ou mudanças históricas reais.

---

<!-- _class: exemplo -->

# Antes da teoria: os grupos mudaram

As mesmas 120 instituições fictícias foram agrupadas duas vezes:

- uma vez com os valores originais;
- outra após colocar as quatro variáveis em escalas comparáveis.

Depois de alinhar apenas os números arbitrários dos grupos, **18 instituições
mudaram de grupo**.

<p class="pergunta">Qual partição revela os grupos “verdadeiros”?</p>

---

# A escala altera quem parece próximo

![w:1040 centralizada Dois painéis mostram as mesmas instituições agrupadas antes e depois da padronização; dezoito casos mudam de grupo.](imagens/unidade_09/01_efeito_padronizacao.svg)

Nenhuma partição é neutra: cada uma responde a uma definição diferente de
semelhança.

---

<!-- _class: atividade -->

# U09-A01 · Padrão, grupo ou hipótese?

**Modalidade:** duplas · **Em aula:** 8 min
**Produto:** afirmação exploratória revisada

Comparem:

1. “o algoritmo formou três clusters”;
2. “existem três tipos naturais de instituição”.

Listem as decisões intermediárias e reescrevam a segunda frase como hipótese que
possa ser confrontada com casos e fontes.

[Guia e notebooks da unidade](../unidade_09/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U09-A01

**Resposta-modelo:** “Com quatro indicadores padronizados, distância euclidiana e K-means com k = 3, apareceram três perfis nesta coleção.”

Confira variáveis, escala, métrica, algoritmo, k e semente. Investigue os perfis em documentos e compare especificações antes de propor uma tipologia histórica.

---

<!-- _class: divisor -->

# 1 · O que significa estar perto?

## Escala, distância e K-means

---

<!-- _class: exemplo -->

# Os números têm escalas muito diferentes

| Variável | Mínimo | Máximo | Unidade |
|---|---:|---:|---|
| itens do acervo | 3.168 | 19.649 | itens |
| eventos anuais | 12,7 | 131,4 | eventos |
| público anual | 4.781 | 35.690 | pessoas |
| orçamento | 230.553 | 1.659.563 | unidades monetárias |

Sem ajuste, diferenças orçamentárias podem dominar a geometria.

---

# Padronizar muda a unidade de comparação

![bg right:42% contain O diagrama mostra como escalas diferentes alteram as distâncias e os agrupamentos.](../unidade_09/imagens/01_escala_distancia.svg)

$$
z_i=\frac{x_i-\bar{x}}{s}
$$

**Exemplo simplificado:** orçamento 1.200.000, média 800.000 e desvio 400.000
produzem $z=(1.200.000-800.000)/400.000=1$.

Leitura: o caso está um desvio-padrão acima da média.

---

# Distância euclidiana: uma linha reta

![bg right:42% contain Pontos em duas dimensões mostram que escalas diferentes modificam a distância e a vizinhança.](../unidade_09/imagens/01_escala_distancia.svg)

$$
d(\mathbf{x},\mathbf{y})=\sqrt{\sum_{j=1}^{p}(x_j-y_j)^2}
$$

**Exemplo:** para $A=(1,2)$ e $B=(4,6)$,
$d=\sqrt{(1-4)^2+(2-6)^2}=\sqrt{25}=5$.

Cada dimensão contribui pela diferença ao quadrado.

---

<!-- _class: exemplo -->

# Veja os centros se moverem no K-means

Escolha dois centros e compare a distância entre cada ponto e os centros atuais. Repare no caso 4 quando as médias mudarem.

![centralizada w:1100 Quatro casos estão nas posições 1, 2, 4 e 10. Com centros 1 e 4, os grupos são 1 e 2, e 4 e 10. As médias mudam os centros para 1,5 e 7. O caso 4 fica mais próximo de 1,5 e muda para o primeiro grupo.](imagens/unidade_09/07_kmeans_passos.svg)

---

# Como o K-means organiza os casos

1. escolhe $k$ centros iniciais;
2. atribui cada caso ao centro mais próximo;
3. recalcula cada centro pela média dos casos;
4. repete atribuição e atualização;
5. para quando a solução deixa de mudar suficientemente.

No exemplo anterior, o caso na posição 4 muda de grupo quando os centros passam para 1,5 e 7. Depois dessa troca, recalcule as médias mais uma vez.

---

# Mais grupos sempre reduzem a inércia

Inércia soma distâncias quadráticas dos casos aos respectivos centros.

- com mais centros, cada caso pode ficar mais perto de algum centro;
- quando $k$ chega ao número de casos, a inércia pode chegar a zero;
- portanto, o menor valor não escolhe sozinho o melhor $k$;
- procure mudança de ritmo e coerência substantiva.

---

# Silhueta compara coesão e separação

![bg right:43% contain O gráfico mostra a silhueta mais alta em três grupos entre as soluções avaliadas.](imagens/unidade_09/02_inercia_silhueta.svg)

$$
s(i)=\frac{b(i)-a(i)}{\max\{a(i),b(i)\}}
$$

**Exemplo:** distância média interna $a=2$ e ao grupo vizinho $b=5$ produzem
$s=(5-2)/5=0{,}60$.

Valores próximos de 1 indicam caso coeso e separado nesta representação.

---

# As duas curvas contam histórias distintas

![w:1040 centralizada A inércia cai continuamente, enquanto a silhueta atinge 0,653 em três grupos e depois diminui.](imagens/unidade_09/02_inercia_silhueta.svg)

Entre $k=2$ e $k=6$, a maior silhueta ocorre em $k=3$. Isso justifica examinar três
grupos; não demonstra que existem três tipos naturais.

---

<!-- _class: atividade -->

# U09-A02 · Escala e número de grupos

**Modalidade:** individual e decisão em dupla · **Em aula:** 10 min
**Produto:** duas soluções comparadas

1. Comparem rótulos com e sem padronização.
2. Examinem $k=2$ a $k=6$.
3. Escolham duas soluções plausíveis.
4. Expliquem o que cada métrica favorece.
5. Registrem a pergunta substantiva ainda sem resposta.

[Guia e notebooks da unidade](../unidade_09/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U09-A02

| Escolha | Leitura possível nesta coleção |
|---|---|
| Sem padronização | Orçamento pode dominar a distância. Confira a tabela cruzada de rótulos. |
| Com padronização, k = 2 | A solução resume dois perfis mais amplos. |
| Com padronização, k = 3 | A solução separa um perfil com mais eventos. |

A inércia tende a cair com mais grupos. A silhueta examina coesão e separação. Compare os casos e a cobertura ao escolher a solução.

---

<!-- _class: divisor -->

# 2 · Uma partição é estável e interpretável?

## Hierarquia, perfis e sensibilidade

---

<!-- _class: exemplo -->

# Cada fusão da hierarquia junta dois grupos

Quatro casos ocupam posições diferentes numa reta. Leia as ligações de baixo para cima e veja quem se junta primeiro.

![centralizada w:1100 Os casos A e B formam o primeiro grupo. Na etapa seguinte, C e D formam o segundo. O corte nesse ponto deixa dois grupos. No dendrograma completo, esses grupos também se unem.](imagens/unidade_09/08_ward_passos.svg)

---

# A hierarquia começa com casos separados

O agrupamento aglomerativo:

1. inicia com um grupo por caso;
2. encontra os grupos mais próximos;
3. funde esse par;
4. recalcula as distâncias;
5. repete até formar uma única árvore.

Pelo critério de Ward, A e B se fundem primeiro no exemplo. Na rodada seguinte, comparamos A–B, C e D para escolher a fusão que menos aumenta a variação interna.

---

# Dendrograma é uma história de fusões

![w:1030 centralizada Casos separados são fundidos sucessivamente; uma linha de corte produz três grupos.](../unidade_09/imagens/02_hierarquia.svg)

A altura representa distância de fusão. A ordem horizontal serve à visualização e
não é uma cronologia nem uma classificação histórica.

---

# Caracterize antes de nomear

![w:1010 centralizada Mapa de calor mostra médias padronizadas de acervo, eventos, público e orçamento nos três grupos.](imagens/unidade_09/03_perfis_grupos.svg)

Comece com descrições: “acervo e orçamento acima da média” ou “eventos acima da
média”. Evite saltar diretamente para “modernas”, “precárias” ou “populares”.

---

# Perfis da base fictícia

| Grupo | Acervo médio | Eventos | Público | Orçamento médio |
|---:|---:|---:|---:|---:|
| 0 | 6.940 | 91 | 17.193 | 764.383 |
| 1 | 4.342 | 18 | 8.647 | 377.325 |
| 2 | 14.517 | 56 | 27.813 | 1.264.128 |

Os números descrevem dimensões simuladas. Nomes interpretativos exigiriam contexto
institucional e documentação externa.

---

# Estabilidade pergunta “a solução resiste?”

Procedimento da unidade:

1. ajustar uma partição de referência;
2. retirar aleatoriamente 20% dos casos;
3. reagrupar os 80% restantes;
4. comparar rótulos dos casos comuns pelo ARI;
5. repetir vinte vezes.

ARI compara partições sem depender dos números atribuídos aos grupos.

---

# Estabilidade perfeita exige desconfiança produtiva

![w:1030 centralizada Vinte barras atingem ARI igual a um nas subamostras da base fictícia.](imagens/unidade_09/04_estabilidade.svg)

As vinte repetições tiveram ARI = 1. Isso confirma que os perfis simulados são muito
nítidos; não valida os nomes, as variáveis ou a generalização externa.

---

<!-- _class: atividade -->

# U09-A03 · Perfil, casos e estabilidade

**Modalidade:** trios · **Em aula:** 12 min
**Produto:** perfil neutro, casos e teste de estabilidade

1. Descrevam os três grupos sem adjetivos valorativos.
2. Leiam dois casos de cada grupo.
3. Comparem hierarquia e K-means.
4. Interpretem mínimo, mediana e máximo do ARI.
5. Proponham nomes somente ao final, marcados como hipóteses.

[Guia e notebooks da unidade](../unidade_09/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U09-A03

| Evidência | Como ler |
|---|---|
| Perfil por grupo | Descreva menores valores médios, mais eventos ou maior acervo e público. Abra dois casos de cada grupo. |
| Ward × K-means | Compare a composição dos grupos e registre instituições que mudam de grupo. |
| Mínimo, mediana e máximo do ARI | Mostram, respectivamente, a pior concordância, a concordância típica e a melhor entre as repetições. |

A concordância descreve a estabilidade do agrupamento na simulação. Os nomes ainda precisam de evidência documental.

---

<!-- _class: divisor -->

# 3 · Como aproximar documentos?

## Agrupamento textual e retorno à leitura

---

# Do texto ao grupo — e de volta ao texto

![w:1050 centralizada Textos tornam-se vetores, recebem grupos e retornam à leitura de termos e documentos.](../unidade_09/imagens/03_textos_clusters.svg)

Uma projeção colorida pode ajudar, mas termos e documentos sustentam a interpretação.

---

<!-- _class: exemplo -->

# Dos vetores aos trechos que ajudam a nomear o grupo

No exemplo do livro, queremos agrupar documentos e depois verificar o que o perfil escolhido deixa de fora.

![centralizada w:1100 Primeiro cada trecho recebe um vetor. A hierarquia reúne vetores em ramos. No grupo Educação, T005 é típico e T022 é um caso de fronteira com teatro e música.](imagens/unidade_09/09_hierarquia_textos_perfil.svg)

---

<!-- _class: exemplo -->

# De embeddings a uma hierarquia de textos

1. Represente cada trecho com um **embedding**.
2. Agrupe os vetores com **Ward**, que trabalha com distância euclidiana e escolhe fusões pelo aumento de dispersão interna.
3. Corte o dendrograma, descreva os grupos com **c-TF-IDF** e confira trechos centrais e de fronteira.

**Leitura do perfil:** o c-TF-IDF destaca termos mais característicos do texto reunido de um grupo.

O grupo **Educação escolar** reúne 60 excertos. Seu caso típico é T005. O trecho de fronteira, T022, também traz *teatro* e *música*.

[Hierarquia, perfis e trechos no mesmo experimento](../livro/capitulos/09-agrupamentos/capitulo.qmd#hierarquia-textual-embeddings)

---

# Três padrões lexicais aparecem

![w:1050 centralizada Três cartões mostram termos característicos de agrupamentos associados provisoriamente a educação, saúde e cultura.](imagens/unidade_09/05_clusters_textuais.svg)

Os grupos têm 60, 66 e 54 documentos; a silhueta cosseno é 0,434. Os nomes são
hipóteses apoiadas em termos — ainda precisam sobreviver aos casos.

---

<!-- _class: exemplo -->

# Um documento distante testa o nome

T071 está mais distante do centro do mesmo grupo:

> “educação escolar ensino colégio livro infância aprendizagem formação teatro música…”

O vocabulário cultural torna o texto híbrido. O caso não precisa ser excluído: ele
mostra que a fronteira temática é graduada.

---

<!-- _class: exemplo -->

# PCA e t-SNE · A vizinhança é uma evidência?

A **PCA** projeta as direções de maior variância. O **t-SNE** procura preservar relações locais e pode mudar de desenho com a inicialização e os parâmetros.

Escolha três documentos próximos no mapa. Compare seus vizinhos na projeção e nos vetores originais antes de interpretar a separação.

[Compare as duas projeções com os mesmos documentos](../livro/capitulos/09-agrupamentos/capitulo.qmd#tsne-vizinhancas)

---

<!-- _class: atividade -->

# U09-A04 · Do vetor ao documento

**Modalidade:** duplas · **Em aula:** 10 min
**Produto:** nome provisório, evidência e exceção

Para cada grupo:

1. proponham um nome apoiado em termos e dois documentos;
2. leiam dois documentos distantes do centro;
3. classifiquem-nos como híbridos, ruidosos ou mal representados;
4. comparem períodos sem afirmar crescimento automático;
5. tentem refutar o próprio nome.

[Guia e notebooks da unidade](../unidade_09/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U09-A04

**Perfil provisório:** Educação escolar. Os termos “educação” e “ensino” ajudam a nomeá-lo. Compare T005, típico, com T022, que também menciona teatro e música.

**Teste contra o nome:** procure casos de fronteira e confira contexto, período e cobertura. Uma proporção diferente por período pode vir da composição dos textos.

Use a mesma conferência para saúde e cultura, como em T057 e T176.

---

<!-- _class: divisor -->

# 4 · Um documento pode misturar temas

## Modelagem de tópicos com LDA

---

# Cluster e tópico respondem diferente

| Cluster | Tópico |
|---|---|
| atribui grupo predominante | atribui mistura de componentes |
| centro resume documentos | distribuição resume palavras |
| fronteiras entre grupos | proporções dentro do documento |
| nomeia conjunto de casos | nomeia padrão vocabular latente |

Ambos dependem do número de componentes e do pré-processamento.

---

# A ideia central do LDA

![w:1040 centralizada Documentos combinam proporções de tópicos, e cada tópico distribui probabilidades entre palavras.](../unidade_09/imagens/04_lda.svg)

“Tópico” é um componente probabilístico. Transformá-lo em tema histórico exige
palavras, documentos, contexto e possibilidade de contestação.

---

# Cada documento possui uma mistura

![bg right:42% contain O diagrama mostra um documento composto por diferentes proporções de três tópicos.](../unidade_09/imagens/04_lda.svg)

$$
\sum_{k=1}^{K}\theta_{d,k}=1
$$

**Exemplo:** para um documento, saúde = 0,60, educação = 0,30 e cultura = 0,10;
$0{,}60+0{,}30+0{,}10=1$.

$\theta_{d,k}$ é a proporção do componente $k$ no documento $d$.

---

# Nomear é produzir uma hipótese interpretativa

Um bom registro preserva:

- palavras de maior peso;
- documentos de alta proporção;
- documentos mistos;
- nome provisório e alternativas;
- justificativa e discordâncias;
- parâmetros e versão da solução.

Outra pessoa deve conseguir discordar do nome sem perder o resultado estatístico.

---

<!-- _class: exemplo -->

# Do perfil do grupo aos tópicos

O **c-TF-IDF** ajuda a descrever o vocabulário que distingue o grupo. O **LDA** estima misturas de tópicos em cada documento.

No livro, ajustamos um LDA para toda a coleção e comparamos os pesos dos mesmos tópicos por grupo de Ward.

| Grupo de Ward | Tópico 0 | Tópico 1 | Tópico 2 |
|---|---:|---:|---:|
| Saúde e atendimento | 0,721 | 0,029 | 0,250 |
| Educação escolar | 0,015 | 0,671 | 0,314 |
| Cultura e patrimônio | 0,675 | 0,012 | 0,314 |

**Discuta:** o que os trechos ajudam a explicar sobre os grupos de Saúde e Cultura, ambos próximos do tópico 0?

[Comparação de tópicos por grupo](../livro/capitulos/09-agrupamentos/capitulo.qmd#hierarquia-textual-embeddings)

---

<!-- _class: gabarito -->

# Gabarito · Leitura do caso

Saúde e Cultura têm peso alto no tópico 0, mas os termos e casos centrais diferem. Compare T010 (atendimento) e T009 (cultura).

Casos como T176, com vocabulário de arte e saúde, mostram por que o tópico pode atravessar grupos. Use os trechos para interpretar os limites dos rótulos.

---

# A média temporal descreve a composição

![w:1030 centralizada Linhas mostram proporções médias de três tópicos em três períodos da base fictícia.](imagens/unidade_09/06_evolucao_topicos.svg)

O tópico 0 vai de 0,473 para 0,376 e depois 0,524. A curva gera uma pergunta; não
explica sozinha mudança histórica.

---

<!-- _class: atividade -->

# U09-A05 · Tópicos como hipóteses

**Modalidade:** grupos de 3 · **Em aula:** 10 min
**Produto:** nomes concorrentes e explicações alternativas

1. Nomeiem cada tópico com palavras e três documentos.
2. Identifiquem ao menos um caso misto.
3. Escolham uma mudança temporal.
4. Formulem uma explicação substantiva e outra ligada ao corpus.
5. Preservem divergências entre os nomes propostos.

[Guia e notebooks da unidade](../unidade_09/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U09-A05

**Nome provisório:** use palavras de maior peso e três excertos representativos por tópico. Compare rótulos como “saúde e atendimento” e “prevenção sanitária”.

**Caso misto:** T176 traz poesia e palco junto de hospital e vacina. Preserve os pesos de mais de um componente.

Para uma curva crescente, compare uma hipótese de mudança substantiva com a de entrada de mais fontes de determinado gênero ou vocabulário.

---

<!-- _class: divisor -->

# 5 · Oficina

## Perfis, agrupamentos, tópicos ou não adoção

---

<!-- _class: atividade -->

# U09-A06 · Incremento do relatório-notebook

**Modalidade:** equipes do projeto · **Em aula:** 40 min
**Produto:** nova seção no mesmo relatório-notebook cumulativo

Incluam:

1. pergunta, unidade e pertinência;
2. representação, escala e distância;
3. duas especificações comparadas;
4. caracterização e estabilidade;
5. casos típicos, exceções, nomes provisórios e limites.

[Guia e notebooks da unidade](../unidade_09/README.md)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U09-A06

**Exemplo de entrega.**

**Pergunta-modelo:** quais perfis aparecem em uma coleção de instituições culturais? Use uma instituição por linha, indicadores padronizados e distância euclidiana.

Compare K-means com k = 2 e k = 3, e confira se Ward ou amostras repetidas preservam os principais casos. Descreva os grupos antes de nomeá-los.

Abra um caso típico e uma exceção. Delimite a conclusão às variáveis, ao recorte e às escolhas usadas.

---

# A linguagem precisa preservar a incerteza

| Evite | Prefira |
|---|---|
| “o algoritmo descobriu três tipos” | “a especificação produziu três grupos” |
| “o grupo 0 é moderno” | “o grupo 0 tem médias maiores nestas variáveis” |
| “o tópico saúde cresceu” | “a proporção média do componente aumentou” |
| “o padrão prova mudança” | “o padrão motiva inspeção documental” |

Nomear é argumentar, não apenas rotular.

---

# Retorno ao exemplo inicial

As 18 instituições que mudaram de grupo não demonstram que uma partição está
“errada”. Elas mostram que:

- escala participa da definição de semelhança;
- alguns casos estão em fronteiras sensíveis;
- nomes precisam declarar a especificação;
- conclusões robustas devem sobreviver a alternativas plausíveis;
- os casos são a evidência que permite interpretar a mudança.

---

<!-- _class: atividade -->

# Saída · Uma descoberta com condições

**Modalidade:** individual · **Tempo:** 5 minutos  
**Produto:** registro no diário de pesquisa

Complete:

> “Sob a representação ______, a distância ______ e a especificação ______,
> apareceu o padrão ______. Ele deve ser testado por ______ e não permite afirmar
> ______.”

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Com indicadores institucionais padronizados, distância euclidiana e K-means com k = 3, um grupo concentra instituições com mais eventos. Vou testar a leitura com documentos de casos centrais e de fronteira. O resultado descreve perfis desta coleção.”

---

<!-- _class: referencias -->

# Referências — 1/2

- Hastie, T.; Tibshirani, R.; Friedman, J. (2009). *The Elements of Statistical Learning*. 2. ed. Springer.
- Kaufman, L.; Rousseeuw, P. J. (1990). *Finding Groups in Data*. Wiley.
- Rousseeuw, P. J. (1987). Silhouettes: a graphical aid to interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics*.
- Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer.

---

<!-- _class: referencias -->

# Referências — 2/2

- Blei, D. M.; Ng, A. Y.; Jordan, M. I. (2003). Latent Dirichlet Allocation. *Journal of Machine Learning Research*, 3.
- Grimmer, J.; Stewart, B. M. (2013). Text as data. *Political Analysis*, 21(3).
- Baumer, E. P. S. et al. (2017). Comparing grounded theory and topic modeling. *ICML Workshop on Human Interpretability in Machine Learning*.
- Scikit-learn Developers. *User Guide*: clustering, K-means, silhueta, TF-IDF e LDA.

**Dados:** inteiramente fictícios, com três perfis e vocabulários inseridos para
ensino. Clusters e tópicos não representam instituições ou grupos sociais reais.
