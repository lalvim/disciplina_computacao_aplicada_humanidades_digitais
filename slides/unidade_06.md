---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 6"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 6

## Associações e grafos

**Problema orientador:** quando um padrão entre dados sustenta uma relação — e quando ele é apenas efeito da forma de observar?

[Capítulo no livro](../livro/capitulos/06-associacao/capitulo.qmd) · [Guia e notebooks](../unidade_06/README.md)

---

# Agenda

1. Distinguir associação, correlação, coocorrência e grafo
2. Comparar categorias com denominadores explícitos
3. Investigar correlações e explicações alternativas
4. Transformar documentos em matrizes relacionais
5. Interpretar centralidade, comunidades e direção
6. Construir uma análise defensável para o projeto

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- formular uma pergunta relacional com unidade definida;
- construir e interpretar uma tabela de contingência;
- ler correlações sem convertê-las em causalidade;
- explicar a projeção de uma matriz bipartida;
- distinguir grau, força e intermediação;
- testar sensibilidade e retornar às fontes;
- justificar o uso — ou a não adoção — de um grafo.

---

# O percurso da unidade

![w:1100 centralizada O percurso liga associação categórica, correlação, coocorrência, matrizes, grafos e retorno aos documentos.](../unidade_06/imagens/00_percurso_associacao.svg)

O método muda; a obrigação de documentar unidades, regras e limites permanece.

---

<!-- _class: exemplo -->

# Base fictícia: registros e documentos

- [`registros_associacao.csv`](../unidade_06/dados/registros_associacao.csv): 80 registros, 1890–1909, em dois períodos e locais.
- [`documentos_entidades.csv`](../unidade_06/dados/documentos_entidades.csv): 24 documentos com listas de entidades mencionadas.
- Variáveis permitem estudar tema, ilustração, extensão, circulação e OCR.

Os padrões foram construídos para demonstrar associação e confundimento. Não
descrevem periódicos, entidades ou relações históricas reais.

---

<!-- _class: exemplo -->

# Como são os dois arquivos de origem?

<div class="duas-colunas">

<div>

### [`registros_associacao.csv`](../unidade_06/dados/registros_associacao.csv)

| id | período | local | tema | extensão |
|---|---|---|---|---:|
| R001 | 1890–1899 | Capital | não | 506 |
| R002 | 1890–1899 | Capital | sim | 438 |
| R003 | 1890–1899 | Interior | não | 356 |

Cada linha é um **registro documental** usado para comparar variáveis. A tabela
mostra apenas cinco das onze colunas.

</div>

<div>

### [`documentos_entidades.csv`](../unidade_06/dados/documentos_entidades.csv)

| id | ano | local | entidades mencionadas |
|---|---:|---|---|
| D001 | 1895 | Capital | Ana F.; Liga Aurora; Escola Livre |
| D002 | 1896 | Interior | Bento R.; Liga Aurora; Sindicato Norte |
| D003 | 1897 | Capital | Ana F.; Jornal Horizonte; Escola Livre |

Cada linha é um **documento** com a lista de entidades que servirá para construir
as coocorrências.

</div>

</div>

---

<!-- _class: exemplo -->

# Como são as duas tabelas?

<div class="duas-colunas">

<div>

### [`arestas_coocorrencia.csv`](../unidade_06/dados/arestas_coocorrencia.csv)

| origem | destino | peso |
|---|---|---:|
| Ana F. | Escola Livre | 3 |
| Bento R. | Liga Aurora | 3 |
| Ana F. | Liga Aurora | 2 |

O peso conta documentos compartilhados. A ordem das duas entidades **não indica
direção**.

</div>

<div>

### [`correspondencia_direta.csv`](../unidade_06/dados/correspondencia_direta.csv)

| remetente | destinatário | ano | cartas |
|---|---|---:|---:|
| Ana F. | Bento R. | 1895 | 1 |
| Bento R. | Dora S. | 1896 | 2 |
| Caio M. | Fábio C. | 1897 | 3 |

Remetente e destinatário definem uma relação **direcionada**, registrada pela
correspondência.

</div>

</div>

---

<!-- _class: exemplo -->

# Antes da teoria: de uma linha à coocorrência

Veja uma linha de [`documentos_entidades.csv`](../unidade_06/dados/documentos_entidades.csv):

| Documento | Ano | Local | Entidades mencionadas |
|---|---:|---|---|
| D001 | 1895 | Capital | Ana F.; Liga Aurora; Escola Livre |

Aqui, **entidade** é uma pessoa, organização ou lugar identificado no documento.
O arquivo registra três menções; ele ainda **não contém relações entre elas**.

Ao escolher o documento inteiro como janela, o método cria três pares:

- Ana F. — Liga Aurora;
- Ana F. — Escola Livre;
- Liga Aurora — Escola Livre.

<p class="pergunta">O que esses pares permitem afirmar — e o que acrescentamos por interpretação?</p>

---

<!-- _class: exemplo -->

# Da incidência às arestas: um exemplo completo

<div class="tres-colunas">

<div>

### 1 · Incidência

| doc. | Ana | Liga | Escola |
|---|---:|---:|---:|
| D001 | 1 | 1 | 1 |
| D003 | 1 | 0 | 1 |
| D011 | 1 | 1 | 0 |

`1` significa que a entidade foi mencionada no documento.

</div>

<div>

### 2 · Projeção

| par | documentos compartilhados |
|---|---|
| Ana–Liga | D001, D011 |
| Ana–Escola | D001, D003 |
| Liga–Escola | D001 |

Comparamos as colunas e contamos os documentos em comum.

</div>

<div>

### 3 · Arestas

| origem | destino | peso |
|---|---|---:|
| Ana | Liga | 2 |
| Ana | Escola | 2 |
| Liga | Escola | 1 |

Cada par vira uma ligação; o peso guarda a contagem.

</div>

</div>

<p class="fonte">Recorte didático de D001, D003 e D011; “Liga” e “Escola” abreviam Liga Aurora e Escola Livre.</p>

---

<!-- _class: atividade -->

# U06-A01 · Que relação está sendo afirmada?

**Em aula:** 8 min, em duplas.

Escolham uma expressão: **circulação correlacionada à extensão** ou **entidades conectadas**. Registrem:

1. A unidade observada e a evidência necessária.
2. Uma conclusão compatível com essa evidência.
3. Uma afirmação que exigiria outras fontes.

[Exemplo resolvido e atividade completa](../unidade_06/00_guia_da_unidade.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U06-A01

**Unidade:** documento. Para investigar circulação e extensão, reúna a circulação estimada e o número de palavras das mesmas fichas e compare os valores em um gráfico.

**Conclusão compatível:** as medidas variam juntas neste conjunto. Para atribuir a circulação à extensão, precisaríamos investigar tipo de periódico, público e outros fatores com novas evidências.

---

<!-- _class: divisor -->

# 1 · Categorias aparecem juntas?

## Primeiro, comparar distribuições com denominadores explícitos

---

# Comece pela tabela de contingência

| Período | Educação: não | Educação: sim | Total da linha |
|---|---:|---:|---:|
| 1890–1899 | 27 | 13 | **40** |
| 1900–1909 | 15 | 25 | **40** |
| **Total da coluna** | **42** | **38** | **80** |

Para perguntar se o tema varia entre períodos, calculamos as proporções **dentro de
cada período**. O denominador é, portanto, o total da linha: 40 documentos.

Exemplo: no segundo período, $25/40=62{,}5\%$ têm o tema educação.

---

<!-- _class: exemplo -->

# Caso 1 · Há associação descritiva

| Período | Educação: não | Educação: sim |
|---|---:|---:|
| 1890–1899 | 67,5% | **32,5%** |
| 1900–1909 | 37,5% | **62,5%** |

A proporção de documentos com o tema aumenta **30 pontos percentuais**. As
distribuições são diferentes, o que constitui evidência descritiva de associação
entre período e tema nesta base.

Ainda não sabemos por que a diferença ocorreu nem se o período a causou.

---

# Voltando ao caso 1: o que esperaríamos sem associação?

![bg right:40% contain A tabela condicional mostra totais de linha e coluna usados para calcular a frequência esperada.](../unidade_06/imagens/01_tabela_condicional.svg)

Se período e tema fossem independentes, a frequência esperada na célula $(i,j)$
seria:

$$
E_{ij}=\frac{n_{i\cdot}n_{\cdot j}}{n}
$$

- $n_{i\cdot}$: total da linha;
- $n_{\cdot j}$: total da coluna;
- $n$: total de documentos.

Para “1890–1899 × sim”: $E=(40\times38)/80=19$.

---

# Observado e esperado

| Célula | Observado $O$ | Esperado $E$ | Diferença |
|---|---:|---:|---:|
| 1890–1899 × não | 27 | 21 | +6 |
| 1890–1899 × sim | 13 | 19 | −6 |
| 1900–1909 × não | 15 | 21 | −6 |
| 1900–1909 × sim | 25 | 19 | +6 |

O padrão é simétrico porque os dois períodos têm o mesmo tamanho nesta base.

---

# Qui-quadrado reúne os desvios

![bg right:40% contain As proporções por período tornam visíveis as diferenças entre frequências observadas e esperadas.](imagens/unidade_06/01_proporcao_tema_periodo.svg)

$$
\chi^2=\sum_{i,j}\frac{(O_{ij}-E_{ij})^2}{E_{ij}}
$$

Na base fictícia:

$$
\chi^2\approx 7{,}22
$$

**Uma célula:** $(27-21)^2/21\approx1{,}71$; a soma das quatro contribuições
produz 7,22.

A estatística cresce quando observado e esperado se afastam, mas também depende
do tamanho da base. Ela não informa sozinha a importância histórica da diferença.

---

# V de Cramér expressa a intensidade

![bg right:40% contain Barras proporcionais mostram a associação entre tema e período](imagens/unidade_06/01_proporcao_tema_periodo.svg)

$$
V=\sqrt{\frac{\chi^2}{n(k-1)}}
$$

Aqui, $n=80$. O menor número de categorias entre linhas e colunas é $k=2$.

Com $\chi^2=7{,}22$, obtemos $V\approx0{,}30$ na escala de 0 a 1. Interprete o valor à luz das categorias e da codificação.

---

<!-- _class: alerta -->

# A associação pode ser produzida pela base

Pergunte antes de interpretar:

- “educação” foi classificada da mesma forma nos dois períodos?
- a preservação documental mudou?
- os gêneros textuais têm composições diferentes?
- o OCR prejudicou um subconjunto?
- cada documento é uma observação comparável?

Um cálculo correto não repara categorias instáveis ou corpus enviesado.

---

<!-- _class: atividade -->

# U06-A02 · Associação categórica documentada

**Modalidade:** grupos de 3 · **Em aula:** 8 min (itens 1–3)<br>
**Versão completa:** 20 min no notebook · **Produto:** tabela, medida e interpretação

1. Escolham duas variáveis categóricas da base.
2. Declarem unidade e denominador.
3. Construam contagens e proporções condicionais.
4. Calculem $\chi^2$ e $V$ quando pertinente.
5. Escrevam uma conclusão limitada e um risco de viés.

[Atividade completa no notebook](../unidade_06/01_associacao_variaveis_categoricas.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U06-A02

| Tema educação | Primeiro período | Segundo período |
|---|---:|---:|
| Fichas observadas | 13 de 40 | 25 de 40 |
| Proporção no período | 32,5% | 62,5% |
| Contagem esperada sob independência | 19 | 19 |

**Contraste:** 30 pontos percentuais. **Medidas da tabela completa:** χ² ≈ 7,22 e V de Cramér ≈ 0,30. Confira a composição por gênero e a regra de codificação antes de interpretar.

---

<!-- _class: divisor -->

# 2 · Duas medidas variam juntas?

## Da distribuição entre categorias à covariação entre quantidades

---

<!-- _class: exemplo -->

# Veja a nuvem antes do coeficiente

![w:1010 centralizada Dispersão de extensão em palavras e número de referências institucionais, distinguindo Capital e Interior.](imagens/unidade_06/02_dispersao_estratificada.svg)

Há tendência positiva, dispersão e diferenças entre estratos. Um único número
resume esses aspectos de maneira incompleta.

---

# Correlação de Pearson

![bg right:43% contain A nuvem de pontos mostra extensão e referências institucionais, com cores para Capital e Interior.](imagens/unidade_06/02_dispersao_estratificada.svg)

$$
r=\frac{\sum_i(x_i-\bar{x})(y_i-\bar{y})}
{\sqrt{\sum_i(x_i-\bar{x})^2\sum_i(y_i-\bar{y})^2}}
$$

$r$ mede direção e intensidade da associação **linear** entre duas variáveis
numéricas. Nesta base, extensão e referências têm $r\approx0{,}53$.

**Exemplo:** os 80 pares `(extensão, referências)` da figura produzem 0,53.

Ele não mede tamanho de efeito em unidades originais nem prova causalidade.

---

<!-- _class: exemplo -->

# Compare os postos de cada documento

Ordene os mesmos três documentos por cada variável. A posição de cada documento na lista vira seu posto.

![centralizada w:1100 Por extensão, A B C recebem postos 1 2 3. Por circulação, A C B recebem postos 1 2 3. Alinhados por documento, os postos da segunda variável são 1 3 2.](imagens/unidade_06/05_postos_spearman.svg)

---

# Spearman observa a ordem

![bg right:43% contain A nuvem de pontos permite observar a ordem crescente usada pela correlação de Spearman.](imagens/unidade_06/02_dispersao_estratificada.svg)

A correlação de Spearman é a correlação de Pearson aplicada aos **postos**:

$$
\rho_s=\operatorname{corr}(R_x,R_y)
$$

Ela é útil quando a relação é monotônica, mas não necessariamente linear, ou
quando valores extremos afetam a escala. Aqui, $\rho_s\approx0{,}51$.

Pearson e Spearman próximos não eliminam a necessidade de olhar o gráfico.

**Exemplo pequeno:** postos $(1,2,3)$ e $(1,3,2)$ produzem $\rho_s=0{,}50$.

---

<!-- _class: exemplo -->

# Ciências Sociais · Quem vai às reuniões?

Em 40 respostas fictícias, compare o comparecimento declarado por vínculo associativo.

| Recorte | Membros | Demais moradores |
|---|---:|---:|
| Todos | 10/20 (50%) | 6/20 (30%) |
| Vila da Praça | 9/15 (60%) | 3/5 (60%) |
| Vila do Alto | 1/5 (20%) | 3/15 (20%) |

Com peso igual para os bairros, ambos ficam em **40%**. Que hipótese sobre composição a tabela permite investigar?

[Caso completo](../livro/capitulos/15-aplicacoes/capitulo.qmd#aplicacao-ciencias-sociais) · [Respostas fictícias](../livro/capitulos/15-aplicacoes/dados/ciencias-sociais.csv)

---

# Correlação não identifica o mecanismo

![w:1020 centralizada Uma correlação observada pode resultar de causalidade direta, causalidade reversa, causa comum, seleção ou coincidência.](../unidade_06/imagens/02_correlacao_causalidade.svg)

O coeficiente responde “como variam juntas nesta base?”, não “o que produziu a
variação?”.

---

<!-- _class: atividade -->

# U06-A03 · Correlação com auditoria

**Modalidade:** duplas · **Em aula:** 8 min (itens 1–3)<br>
**Versão completa:** 25 min no notebook · **Produto:** gráfico, coeficientes e sensibilidade

1. Escolham duas variáveis numéricas e justifiquem a pergunta.
2. Inspecionem o diagrama de dispersão.
3. Calculem Pearson e Spearman.
4. Estratifiquem ou removam justificadamente um caso influente.
5. Formulem uma conclusão e duas explicações alternativas.

[Atividade completa no notebook](../unidade_06/02_correlacao_variaveis_numericas.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U06-A03

**Exemplo:** circulação estimada × extensão do documento.

| Recorte | Pearson | Spearman |
|---|---:|---:|
| Todo o corpus | 0,530 | 0,513 |
| Capital | 0,366 | 0,354 |
| Interior | 0,606 | 0,586 |

A associação é positiva no corpus e varia por local. Examine as três nuvens e teste se gênero ou casos extremos explicam parte da diferença.

---

<!-- _class: divisor -->

# 3 · Como documentos viram relações?

## Da tabela de registros à construção de arestas documentais

---

# Coocorrência depende de uma janela

“Ocorrer junto” pode significar:

- no mesmo documento;
- no mesmo parágrafo;
- na mesma frase;
- a até cinco palavras de distância;
- no mesmo evento ou carta.

Janelas amplas capturam mais contexto e mais ruído; janelas estreitas podem perder
relações discursivas distantes.

---

# A matriz de incidência conserva dois tipos de nó

Seja $B$ a matriz documento × entidade:

| Documento | Ana F. | Liga Aurora | Escola Livre |
|---|---:|---:|---:|
| D001 | 1 | 1 | 1 |
| D003 | 1 | 0 | 1 |
| D011 | 1 | 1 | 0 |

Cada célula informa se a entidade foi registrada naquele documento. As três linhas
foram retiradas da base fictícia; outras entidades desses documentos foram omitidas
apenas para simplificar o quadro.

---

# A projeção multiplica incidências

![bg right:40% contain Documentos e entidades produzem uma projeção entre entidades](../unidade_06/imagens/03_projecao_bipartida.svg)

Em $W=B^{\mathsf T}B$, a diagonal conta os documentos de cada entidade. Fora da diagonal, $W_{ij}$ conta os documentos compartilhados.

Ana F. e Liga Aurora aparecem juntas em D001 e D011, então o peso é 2. Retiramos a diagonal ao criar as arestas.

---

# Coocorrência não é correspondência

| Coocorrência | Correspondência |
|---|---|
| construída pelo analista | registrada por envio/recebimento |
| geralmente simétrica | naturalmente dirigida |
| “aparecem no mesmo contexto” | “A enviou carta a B” |
| depende da janela | depende do evento documentado |

As duas podem ser representadas como grafos, mas suas arestas possuem ontologias
diferentes.

Somente depois de definir essa ontologia faz sentido calcular a estrutura do grafo.

---

<!-- _class: atividade -->

# U06-A04 · Matriz relacional auditável

**Modalidade:** grupos de 3 · **Em aula:** 8 min (itens 1, 2 e 5)<br>
**Versão completa:** 25 min no notebook · **Produto:** matriz, arestas e trilha de fonte

1. Definam a unidade e a janela de coocorrência.
2. Construam uma pequena matriz documento–entidade.
3. Projetem $W=B^{\mathsf T}B$ e retirem a diagonal.
4. Escolham uma aresta e recuperem os documentos que a geraram.
5. Expliquem o que a aresta significa — e o que não significa.

[Atividade completa no notebook](../unidade_06/03_coocorrencia_e_matrizes_relacionais.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U06-A04

**Janela:** um documento. Cada 1 indica uma menção à entidade.

| Documento | Ana F. | Liga Aurora | Escola Livre |
|---|:---:|:---:|:---:|
| D001 | 1 | 1 | 1 |
| D003 | 1 | 0 | 1 |
| D011 | 1 | 1 | 0 |

**Projeção:** Ana F. e Liga Aurora aparecem juntas em D001 e D011. A aresta pesa 2. Retire a diagonal ao montar a lista de pares. Para investigar contato, procure evidência direta.

---

<!-- _class: divisor -->

# 4 · O que a estrutura do grafo mostra?

## Medidas estruturais somente depois da definição das arestas

---

# Vocabulário mínimo de um grafo

Um grafo $G=(V,E)$ contém:

- $V$: conjunto de nós;
- $E$: conjunto de arestas;
- direção, quando A → B difere de B → A;
- peso, quando a intensidade registrada varia;
- atributos de nós ou arestas, quando documentados.

Antes de calcular, traduza cada elemento para o domínio histórico.

---

<!-- _class: exemplo -->

# Um grafo projetado da base fictícia

![w:1050 centralizada Grafo de coocorrência com quatorze entidades, quarenta e duas arestas e nós dimensionados pela soma dos pesos.](imagens/unidade_06/03_rede_coocorrencia.svg)

A posição organiza o desenho. O tamanho representa força; a espessura representa
coocorrências. Nenhuma coordenada equivale a lugar ou proximidade histórica.

---

# Grau: quantos vizinhos?

![bg right:40% contain O diagrama contrasta grau, força e intermediação em pequenos grafos.](../unidade_06/imagens/04_centralidades.svg)

Para um grafo simples não dirigido:

$$
C_D(v)=\frac{\deg(v)}{n-1}
$$

**$C_D(v)$ é a centralidade de grau normalizada do nó $v$.** Ela transforma o
número de vizinhos em uma proporção dos vizinhos possíveis.

Na projeção fictícia, Jornal Horizonte possui grau 11 entre 13 vizinhos possíveis.

**Exemplo:** $C_D=11/13\approx0{,}846$.

Grau alto significa muitos parceiros registrados segundo a regra de aresta — não
necessariamente influência ou prestígio.

---

# Força: quanto peso incidente?

![bg right:40% contain A espessura das arestas representa o peso](../unidade_06/imagens/04_centralidades.svg)

A **força** é a soma dos pesos das arestas ligadas ao nó: $s(v)=\sum_u w_{vu}$. Pesos 3, 2 e 1 dão força 6.

Jornal Horizonte tem força 16 e Liga Aurora, 14. Leia esses valores na unidade do peso, como documentos compartilhados ou cartas.

---

# Intermediação: quantos caminhos passam pelo nó?

![bg right:40% contain Um nó faz a ponte entre partes de um grafo](../unidade_06/imagens/04_centralidades.svg)

A **intermediação** soma, para cada par de nós, a fração dos caminhos mínimos que passa pelo nó estudado.

Na projeção, Jornal Horizonte tem intermediação normalizada de cerca de 0,311. Que documentos sustentam as arestas que lhe dão posição de ponte?

---

# Grafos dirigidos preservam assimetria

Em correspondência:

- grau de saída: quantos destinatários distintos;
- grau de entrada: quantos remetentes distintos;
- força de saída: quantas cartas enviadas;
- força de entrada: quantas cartas recebidas.

Converter A → B em A — B apaga quem enviou, quem recebeu e possíveis assimetrias.

---

# Comunidades são partições algorítmicas

Algoritmos de comunidades procuram subconjuntos mais densamente conectados segundo
um critério. O resultado pode variar com:

- algoritmo e parâmetros;
- pesos e direção;
- resolução escolhida;
- nós ou arestas ausentes;
- regra que construiu o grafo.

“Comunidade detectada” não é sinônimo automático de grupo social autoconsciente.

---

<!-- _class: divisor -->

# 5 · Oficina

## Escolher um método pertinente e fechar a cadeia argumentativa

---

# Uma análise defensável forma uma cadeia

![w:1080 centralizada Pergunta, unidade, construção, resultado, casos e limite formam a cadeia de uma análise defensável.](../unidade_06/imagens/05_cadeia_argumento.svg)

Se um elo não puder ser explicado, o resultado ainda não está pronto para compor
o argumento do projeto.

---

<!-- _class: atividade -->

# U06-A06 · Oficina de associação ou grafo

**Modalidade:** equipes · **Em aula:** 35 min · **Versão completa:** 55 min<br>
**Produto:** seção iniciada em aula e concluída no relatório-notebook cumulativo

Escolham uma trilha:

- **A — associação:** duas variáveis categóricas ou numéricas;
- **B — grafo:** relação documental com nós e arestas definidos;
- **C — não adoção:** demonstração de por que esses métodos não são pertinentes.

Não entreguem um notebook separado.

[Atividade completa no notebook](../unidade_06/05_oficina_associacao_ou_rede.ipynb)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U06-A06

| Trilha | O que entregar | Conferência |
|---|---|---|
| A · Associação | Dispersão, Pearson e Spearman para circulação e extensão | Abra casos atípicos e compare os coeficientes por local. |
| B · Grafo | Rede de coocorrência com IDs dos documentos que sustentam cada aresta | Refaça a análise usando um limiar de peso maior. |
| C · Adiamento | Justificativa do adiamento e lista de fontes ou evidências necessárias | Mostre o limite: listas de nomes registram presença conjunta; contato exige evidência direta. |

Incorpore a decisão ao mesmo relatório-notebook.

---

<!-- _class: atividade -->

# U06-A07 · Revisão por pares

**Modalidade:** troca entre equipes · **Em aula:** 10 min · **Versão completa:** 18 min<br>
**Produto:** parecer curto com uma força e duas revisões

Verifiquem:

- unidade e denominador estão explícitos?
- relação observada e inferência estão separadas?
- gráfico ou grafo pode ser auditado nos dados?
- há análise de sensibilidade e retorno a casos?
- o limite modifica concretamente a conclusão?

[Atividade completa no notebook](../unidade_06/05_oficina_associacao_ou_rede.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U06-A07

**Força:** a aresta Ana–Liga pode ser conferida em D001 e D011.

**Revisão 1:** declarar que cada documento é uma janela e que o peso conta documentos distintos.

**Revisão 2:** refazer a projeção com peso mínimo 2 e explicar como as arestas restantes afetam a conclusão sobre o acervo.

---

# Retorno ao caso inicial

Ana F., Liga Aurora e Escola Livre no mesmo documento permitem afirmar:

> as três entidades compartilham um contexto documental segundo a janela definida.

Não permitem, sem leitura adicional, afirmar:

- filiação;
- contato direto;
- colaboração;
- influência;
- concordância política.

---

# Síntese

1. Associação exige unidade e denominador.
2. Correlação descreve covariação, não mecanismo causal.
3. Coocorrência depende de uma janela construída.
4. Projeções facilitam a análise e perdem contexto.
5. Centralidades têm significados distintos.
6. Comunidades algorítmicas não são grupos sociais por definição.
7. Toda medida deve retornar aos documentos.

---

<!-- _class: atividade -->

# Saída · Complete três frases

**Modalidade:** individual · **Tempo:** 5 minutos  
**Produto:** registro no diário de pesquisa

1. “Minha unidade relacional é…”
2. “A decisão que mais pode alterar o resultado é…”
3. “Minha conclusão não pode ultrapassar…”

Use as respostas para abrir a seção da Unidade 6 no relatório-notebook.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Minha unidade de coocorrência é o documento. Trocar a janela para parágrafo pode eliminar arestas. Minha conclusão vale para menções conjuntas nas fichas examinadas.”

---

<!-- _class: referencias -->

# Referências — 1/2

- Agresti, A. (2018). *An Introduction to Categorical Data Analysis*. Wiley.
- Cramér, H. (1946). *Mathematical Methods of Statistics*. Princeton University Press.
- Pearson, K. (1896). Mathematical contributions to the theory of evolution. III. *Philosophical Transactions of the Royal Society A*, 187, 253–318.
- Spearman, C. (1904). The proof and measurement of association between two things. *The American Journal of Psychology*, 15(1), 72–101.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*. Cambridge University Press.

---

<!-- _class: referencias -->

# Referências — 2/2

- Freeman, L. C. (1978/1979). Centrality in social networks: Conceptual clarification. *Social Networks*, 1(3), 215–239.
- Grandjean, M. (2016). A social network analysis of Twitter: Mapping the digital humanities community. *Cogent Arts & Humanities*, 3(1).
- Moretti, F. (2011). *Network Theory, Plot Analysis*. Stanford Literary Lab.
- Newman, M. (2010). *Networks: An Introduction*. Oxford University Press.
- Wasserman, S.; Faust, K. (1994). *Social Network Analysis: Methods and Applications*. Cambridge University Press.
- NetworkX Developers. *NetworkX documentation*. https://networkx.org/documentation/stable/
