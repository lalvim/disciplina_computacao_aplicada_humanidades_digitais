---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 4"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 4

## Exploração quantitativa, textual e visual

**Problema orientador:** como conhecer padrões, diferenças, erros e limites de uma base antes de aplicar modelos?

[Capítulo no livro](../livro/capitulos/04-exploracao/capitulo.qmd) · [Guia e notebooks](../unidade_04/README.md)

---

# Agenda

1. Classificar variáveis e denominadores
2. Descrever centro, dispersão e distribuição
3. Explorar frequências e contextos textuais
4. Escolher gráficos segundo a pergunta
5. Retornar dos agregados aos documentos
6. Produzir um relatório exploratório auditável

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- distinguir variáveis categóricas, numéricas e temporais;
- calcular e interpretar frequências, centro e dispersão;
- inspecionar distribuições sem excluir casos automaticamente;
- documentar tokenização, concordâncias, colocações e diversidade;
- escolher visualizações coerentes e acessíveis;
- separar descrição, interpretação, hipótese e limite;
- produzir um relatório que prepare comparações futuras.

---

# O percurso da unidade

![w:1110 centralizada Cinco etapas ligam base documentada, descrição, visualização, leitura próxima e formulação de hipóteses, com retorno às decisões.](../unidade_04/imagens/00_percurso_exploracao.svg)

Explorar formula hipóteses; não confirma retrospectivamente o que foi encontrado.

<p class="fonte">Tukey (1977); Arnold e Tilton (2019).</p>

---

<!-- _class: exemplo -->

# Base fictícia usada na exploração

- **Unidade de observação:** 24 documentos simulados, de 1890 a 1901.
- **Estratos equilibrados:** Capital/Interior e três gêneros documentais.
- **Temas:** educação, trabalho, progresso e saúde.
- **Variáveis:** palavras, pessoas, páginas e texto preservado.

A base contém padrões e um caso extremo inseridos para ensino. Os resultados não
descrevem coleções históricas reais.

---

<!-- _class: exemplo -->

# Antes da teoria: a mesma média

<div class="duas-colunas">

<div class="cartao">

### Coleção A

4 · 4 · 4 · 4 · 4

**Média:** 4

</div>

<div class="cartao">

### Coleção B

0 · 2 · 4 · 6 · 8

**Média:** 4

</div>

</div>

<br>

> Se o centro é igual, as coleções podem ser descritas da mesma maneira?

---

# Um resumo nunca é a distribuição inteira

A média não mostra:

- concentração ou dispersão;
- assimetria;
- valores extremos;
- composição dos grupos;
- contexto dos documentos;
- escolhas que produziram a medida.

<p class="pergunta">Explorar é combinar resumos, visualizações e retorno aos casos.</p>

---

<!-- _class: atividade -->

# U04-A01 · Diagnóstico

**Modalidade:** individual · **Em aula:** 8 min
**Produto:** previsão e teste esperado

Escolha uma variável da sua base e responda:

1. que padrão você espera observar?
2. por que espera esse padrão?
3. que saída poderia contradizer sua expectativa?
4. que resultado indicaria erro ou problema de qualidade?

> Registrar a previsão ajuda a distinguir descoberta de expectativa posterior.

[Atividade completa no notebook](../unidade_04/00_guia_da_unidade.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U04-A01

**Previsão-modelo:** espero que notícias tenham menos palavras do que editoriais, porque os gêneros usam espaços editoriais diferentes.

**Como testar:** veja as distribuições por gênero e compare as medianas. Notícias com mediana igual ou maior contrariam a previsão.

**Qualidade:** zero em um documento com texto ou uma unidade de contagem diferente exige conferir o original e a regra.

---

<!-- _class: divisor -->

# 1 · O que cada variável permite dizer?

## Escala conceitual antes do cálculo

---

<!-- _class: exemplo -->

# Três números com papéis diferentes

| Valor registrado | Papel | Operação defensável? |
|---|---|---|
| `D023` | identificador | localizar e relacionar |
| `1900` | ano no calendário | ordenar e calcular durações com cautela |
| `2100` | número de palavras | somar, comparar e calcular proporções |

Todos podem aparecer como números no arquivo. Isso não os torna a mesma espécie
de variável.

---

# Categóricos

| Subtipo | O que permite afirmar | Exemplo |
|---|---|---|
| nominal | valores distinguem categorias sem ordem | gênero, local, tema |
| ordinal | categorias possuem ordem, mas distância desconhecida | conservação: baixa, média, alta |

Para nominais, frequências, proporções e moda podem fazer sentido. Média de
rótulos codificados como `1`, `2`, `3` não cria distância substantiva.

<p class="fonte">Stevens (1946).</p>

---

# Numéricos

| Subtipo | Propriedade | Exemplo didático |
|---|---|---|
| intervalar | diferenças comparáveis; zero convencional | escore padronizado |
| razão | diferenças e proporções interpretáveis; zero significativo | palavras, pessoas, páginas |

“Discreto ou contínuo” é uma distinção complementar. `palavras` é contagem
discreta e variável de razão.

---

# Frequência e proporção

![bg right:38% contain Barras mostram seis documentos sobre educação entre vinte e quatro documentos.](imagens/unidade_04/00_barras_temas.svg)

Se $x_i$ é a categoria do documento $i$:

$$
f_k=\sum_{i=1}^{n}\mathbf{1}(x_i=k),
\qquad
p_k=\frac{f_k}{n}
$$

Para o tema educação:

$$
f_{\mathrm{educacao}}=6,
\qquad
p_{\mathrm{educacao}}=\frac{6}{24}=0{,}25
$$

Declare sempre o denominador: aqui contamos **documentos**, não menções ou
importância histórica.

---

<!-- _class: exemplo -->

# Onde está o centro desta distribuição?

![w:1050 centralizada Vinte e quatro documentos aparecem por extensão; média e mediana são marcadas, e D023 está isolado à direita.](imagens/unidade_04/01_centro_e_extremo.svg)

D023 desloca a média para a direita. A mediana responde menos ao caso extremo.

---

# Média: equilíbrio do total

![bg right:38% contain Pontos mostram valores concentrados e um valor extremo deslocando a média.](imagens/unidade_04/01_centro_e_extremo.svg)

$$
\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i
$$

Na base:

- $n=24$ documentos;
- $\bar{x}\approx701{,}6$ palavras;
- todos os valores participam do cálculo;
- um caso muito extenso altera o resultado.

A média faz sentido quando somar e redistribuir igualmente possui interpretação.

**Exemplo menor:** $(500+700+900)/3=700$ palavras.

---

# Mediana: centro da ordenação

![bg right:38% contain Pontos ordenados mostram a mediana no centro e a média sensível ao valor extremo.](imagens/unidade_04/01_centro_e_extremo.svg)

$$
\widetilde{x}=
\begin{cases}
x_{((n+1)/2)}, & n\ \mathrm{impar},\\[4pt]
\dfrac{x_{(n/2)}+x_{(n/2+1)}}{2}, & n\ \mathrm{par}
\end{cases}
$$

Na base, $\widetilde{x}=621{,}5$ palavras. A mediana depende da posição ordenada,
não da distância de todos os valores ao centro.

**Exemplo:** em 300, 600 e 1.500, a mediana é 600.

---

<!-- _class: exemplo -->

# Mesmo centro, dispersões diferentes

Retome as coleções:

- A: 4, 4, 4, 4, 4 — amplitude 0;
- B: 0, 2, 4, 6, 8 — amplitude 8.

Ambas têm média e mediana iguais a 4. Para distingui-las, precisamos medir o
afastamento entre os valores.

---

# Amplitude e intervalo interquartil

![bg right:40% contain Histograma e boxplot mostram extremos e a metade central da distribuição.](imagens/unidade_04/02_histograma_boxplot.svg)

$$
A=x_{\max}-x_{\min}
$$

$$
IQR=Q_3-Q_1
$$

- amplitude usa somente mínimo e máximo;
- $Q_1$ e $Q_3$ delimitam a metade central;
- IQR é mais resistente a extremos;
- convenções de quartis podem produzir resultados diferentes.

**Exemplo da base:** $A=2100-320=1780$ e
$IQR=848{,}75-459=389{,}75$ palavras.

---

# Variância e desvio-padrão amostrais

![bg right:40% contain Pontos e marcadores de centro mostram distâncias diferentes em relação à média.](imagens/unidade_04/01_centro_e_extremo.svg)

$$
s^2=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2,
\qquad
s=\sqrt{s^2}
$$

- variância fica em unidades ao quadrado;
- desvio-padrão retorna à unidade original;
- ambos respondem fortemente a extremos;
- $n-1$ corresponde a `ddof=1` no pandas.

**Exemplo da base:** $s=372{,}54$ palavras; a variância correspondente é
$s^2\approx138.787$ palavras².

---

# Um boxplot sinaliza; não condena

![bg right:40% contain O boxplot destaca D023 além do limite superior sem classificá-lo automaticamente como erro.](imagens/unidade_04/02_histograma_boxplot.svg)

$$
L_{\mathrm{inf}}=Q_1-1{,}5\,IQR,
\qquad
L_{\mathrm{sup}}=Q_3+1{,}5\,IQR
$$

Na base, $L_{\mathrm{sup}}=1433{,}375$. D023 possui 2.100 palavras e deve ser
inspecionado.

“Fora do limite” não significa automaticamente erro, fraude ou caso descartável.

---

# Distribuição e caso extremo

![w:1050 centralizada Histograma mostra intervalos da extensão; boxplot sinaliza D023 como caso afastado.](imagens/unidade_04/02_histograma_boxplot.svg)

A proveniência informa que D023 foi criado deliberadamente para fins didáticos.
Sem esse contexto, poderíamos interpretar incorretamente sua origem.

---

# Duas categóricas: contingência

![bg right:38% contain Barras por categoria ajudam a comparar contagens e proporções condicionais.](imagens/unidade_04/00_barras_temas.svg)

Se $A$ é gênero e $B$ é tema:

$$
n_{ij}=\sum_{r=1}^{n}\mathbf{1}(A_r=i\land B_r=j),
\qquad
p_{j\mid i}=\frac{n_{ij}}{\sum_j n_{ij}}
$$

- $n_{ij}$ conta documentos na combinação;
- $p_{j\mid i}$ divide pelo total do gênero $i$;
- contagem e proporção por linha respondem perguntas diferentes;
- padrão descritivo não é teste ou explicação causal.

**Exemplo:** 2 das 8 cartas tratam de educação; logo, $p=2/8=25\%$.

---

<!-- _class: atividade -->

# U04-A02 · Exploração quantitativa

**Modalidade:** individual + discussão · **Em aula:** 12 min
**Produto:** perfil quantitativo interpretado

Classifique variáveis; escolha uma medida de centro e uma de dispersão; declare
denominadores; examine um extremo e uma contingência.

Para cada resultado, separe: **descrição, interpretação, hipótese e limite**.

[Atividade completa no notebook](../unidade_04/01_exploracao_quantitativa.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U04-A02

**Resultado:** extensão em palavras é numérica. Gênero e tema são categóricos. Nos 24 documentos, média ≈ 701,6 e mediana ≈ 621,5 palavras.

**Dispersão:** o IQR é cerca de 389,8 palavras e D023 tem 2.100. Confira o caso antes de interpretar a média.

**Contingência:** para a composição temática de cada gênero, divida cada célula pelo total daquele gênero. A concentração observada sugere uma hipótese sobre a coleção.

---

<!-- _class: divisor -->

# 2 · O que as contagens textuais deixam de fora?

## Do token ao contexto e de volta ao documento

---

<!-- _class: exemplo -->

# De uma frase a três tokens de conteúdo

A regra deste exercício põe as letras em minúsculas, separa palavras e permite retirar palavras funcionais antes de contar.

![centralizada w:1100 A frase A escola noturna abre é segmentada nos tokens a, escola, noturna e abre. Retirar a palavra funcional a deixa três tokens de conteúdo.](imagens/unidade_04/08_tokenizacao_exemplo.svg)

---

# Texto preservado → unidades contáveis

![w:1110 centralizada O texto preservado passa por normalização, tokenização, filtro e contagem, com possíveis perdas em cada etapa.](../unidade_04/imagens/02_fluxo_tokenizacao.svg)

Calcule tokens por documento para não criar bigramas entre o fim de um texto e o
início do seguinte.

---

# Frequência absoluta e relativa

![bg right:38% contain Barras comparam frequências textuais](imagens/unidade_04/05_frequencias_textuais.svg)

Se **escola** aparece 24 vezes em 912 tokens, sua frequência absoluta é 24 e a relativa é $24/912\approx2{,}6\%$.

Declare o denominador: todos os tokens ou somente os que permaneceram após a filtragem.

---

<!-- _class: exemplo -->

# Lematização amplia a busca. E o sentido?

Num corpus fictício de oito excertos, **assembleia** aparece duas vezes na forma singular e quatro quando juntamos o plural pelo lema.

A busca pelo lema **banco** também devolve quatro ocorrências. A concordância separa as que tratam de mobiliário das que tratam de crédito.

**Experimente:** escreva uma regra para contar somente o sentido financeiro. Que palavras vizinhas ajudariam?

[Exemplo e código no livro](../livro/capitulos/04-exploracao/capitulo.qmd#lematizacao) · [Oito excertos](../livro/capitulos/04-exploracao/dados/trechos-lemas.csv)

---

<!-- _class: gabarito -->

# Gabarito · Leitura do caso

| Sentido de “banco” | Pistas na concordância | Casos do exercício |
|---|---|---|
| Financeiro | Empréstimo, crédito ou operação bancária | L05 e L07 |
| Mobiliário | Praça, sentar ou descansar | L04 e L06 |

Classifique pela frase inteira e separe os casos ambíguos para revisão.

---

<!-- _class: exemplo -->

# Uma janela de duas palavras caminha pelo texto

Leia “a escola noturna abre” como quatro tokens. A cada movimento, forme um par com as duas palavras que a janela cobre.

![centralizada w:1100 Três janelas sucessivas destacam a escola, escola noturna e noturna abre. A janela reinicia no próximo documento.](imagens/unidade_04/07_janelas_bigramas.svg)

---

# N-gramas respeitam fronteiras

Um bigrama é um par adjacente $(t_i,t_{i+1})$ dentro de um documento.

Contar n-gramas pode revelar expressões como:

- “escola noturna”;
- “instrução pública”;
- “trabalho nas oficinas”.

Frequência conjunta, porém, pode apenas refletir palavras muito frequentes. Uma
medida de associação compara a coocorrência com suas marginais.

---

# Informação mútua pontual

![bg right:40% contain O diagrama mostra frequência conjunta comparada às frequências marginais de um bigrama.](../unidade_04/imagens/02_anatomia_pmi.svg)

$$
PMI(a,b)=\log_2\!\left(\frac{P(a,b)}{P_L(a)P_R(b)}\right)
=\log_2\!\left(\frac{c(a,b)N_b}{c_L(a)c_R(b)}\right)
$$

- $c(a,b)$: frequência do bigrama;
- $N_b$: total de bigramas;
- $c_L(a)$ e $c_R(b)$: frequências nas posições esquerda e direita.

A medida favorece eventos raros. Exija frequência mínima e examine concordâncias.

**Exemplo didático:** com $c(a,b)=3$, $N_b=10$ e marginais 3 e 3,
$PMI=\log_2(30/9)\approx1{,}74$.

---

<!-- _class: exemplo -->

# Diversidade depende do tamanho

![bg right:40% contain Dois painéis mostram que a TTR bruta cai com a extensão do texto.](imagens/unidade_04/06_ttr_bruta_padronizada.svg)

$$
TTR(d)=\frac{V_d}{N_d}
$$

- $V_d$: formas distintas no documento;
- $N_d$: total de tokens.

Textos maiores tendem a repetir palavras e apresentar TTR menor. Comparar valores
brutos pode confundir diversidade com extensão.

**Exemplo:** 5 formas distintas em 8 tokens produzem $TTR=5/8=0{,}625$.

---

<!-- _class: atividade -->

# U04-A03 · Exploração textual

**Modalidade:** individual + leitura em dupla · **Em aula:** 12 min
**Produto:** perfil textual com retorno aos trechos

Documente tokenização, frequências e denominadores, uma concordância, n-gramas,
PMI com frequência mínima e TTR controlada por tamanho.

Selecione apenas resultados que mereçam seguir para visualização e interpretação.

[Atividade completa no notebook](../unidade_04/02_exploracao_textual.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U04-A03

**Procedimento:** preserve o texto, declare normalização, fronteiras e lista de palavras funcionais. Após o filtro, “escola” ocorre 24 vezes em 600 tokens de conteúdo.

**Contexto:** leia a concordância e confira `escola noturna` como bigrama. Informe o mínimo de ocorrências e as marginais por posição ao usar PMI.

**Tamanho:** a TTR bruta de D001 e D003 se aproxima ao usar segmentos de 19 tokens. Compare a repetição e os trechos antes de interpretar.

---

<!-- _class: divisor -->

# 3 · O gráfico responde a qual pergunta?

## Visualização exploratória como argumento

---

# Escolha pela pergunta e pela variável

![w:1100 centralizada Perguntas sobre categorias, distribuição, relação, tempo e termos conduzem a famílias gráficas diferentes.](../unidade_04/imagens/03_escolha_grafico.svg)

Gráficos incorporam decisões sobre seleção, agregação, escala e incerteza.

<p class="fonte">Drucker (2011).</p>

---

# Barras: comparar categorias

Use quando a pergunta envolve contagens ou proporções por categoria.

Inclua:

- categorias e ordem justificadas;
- eixo começando em zero, salvo motivo explícito;
- contagem ou proporção;
- denominador;
- tabela equivalente;
- observação sobre categorias ausentes ou agregadas.

Na base fictícia, quatro barras iguais são uma propriedade construída.

---

# Histograma: a forma depende dos intervalos

![bg right:40% contain Histograma e boxplot representam a mesma distribuição de extensões com resumos diferentes.](imagens/unidade_04/02_histograma_boxplot.svg)

$$
h_j=\sum_{i=1}^{n}\mathbf{1}(b_{j-1}<x_i\le b_j)
$$

Alterar os limites $b_j$ muda a forma visível sem mudar os documentos.

**Exemplo:** no intervalo $300<x\leq500$, a base contém 8 documentos.

O histograma mostra concentração e caudas; o boxplot resume quartis e sinaliza
casos. Juntos, eles ajudam a selecionar documentos para inspeção.

---

# Dispersão: duas quantidades por documento

![w:980 centralizada Pontos mostram páginas e palavras por documento; formas distinguem gêneros e D023 é identificado.](imagens/unidade_04/03_dispersao_paginas_palavras.svg)

Cada ponto é um documento. O padrão visual não demonstra que páginas causam mais
palavras nem que todos os gêneros seguem a mesma relação.

---

# Tempo: agregação pode fabricar continuidade

![centralizada w:725 Cruzes marcam documentos e círculos marcam as médias anuais](imagens/unidade_04/04_serie_temporal.svg)

**1900:** D011 tem 790 palavras e D023, 2.100. A média de 1.445 resume os dois documentos. Justifique que evidência ajudaria a investigar uma mudança histórica.

---

# Toda figura precisa de uma tabela equivalente

Uma visualização auditável inclui:

- pergunta respondida;
- título informativo;
- eixos, escalas e unidades;
- denominador e agregação;
- tabela dos valores representados;
- descrição alternativa;
- padrão, caso, interpretação e limite.

Cor não pode ser o único meio de distinguir grupos.

---

<!-- _class: atividade -->

# U04-A04 · Visualização exploratória

**Modalidade:** produção individual + teste com colega · **Em aula:** 10 min
**Produto:** conjunto de figuras justificadas

Para cada figura, entregue tabela, descrição alternativa, escala, padrão, caso,
limite e hipótese. Explique por que a família gráfica responde à pergunta.

Selecione quatro figuras complementares — não quatro versões da mesma informação.

[Atividade completa no notebook](../unidade_04/03_visualizacao_exploratoria.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U04-A04

| Pergunta | Figura | O que conferir nos dados |
|---|---|---|
| Como os temas se distribuem? | Barras | São seis fichas por tema neste corpus. |
| Qual é a distribuição das extensões? | Histograma ou boxplot | D023 tem 2.100 palavras. |
| Páginas e palavras variam juntas? | Dispersão | Compare documentos com o mesmo número de páginas. |
| Que casos alteram a média anual? | Média anual e pontos individuais | D023 eleva a média de 1900, que tem dois registros. |

Acompanhe cada figura com tabela, unidade, escala e texto alternativo.

---

<!-- _class: divisor -->

# 4 · Oficina: relatório exploratório

## De resultados isolados a uma cadeia de evidência

---

<!-- _class: atividade -->

# U04-A05 · Produto da oficina

**Modalidade:** elaboração individual · **Em aula:** 38 min
**Produto:** relatório exploratório curto e auditável

Inclua:

- escopo e qualidade da base;
- perfil quantitativo e textual;
- quatro figuras com tabelas equivalentes;
- retorno a três casos;
- até três hipóteses alternativas;
- limites e instruções de reprodução.

Não inclua testes de significância: eles pertencem à Unidade 5.

[Atividade completa no notebook](../unidade_04/04_oficina_relatorio_exploratorio.ipynb)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U04-A05

**Exemplo de entrega.**

**Relatório-modelo:** descreva as 24 fichas e a origem simulada. Mostre temas, extensões, páginas × palavras e variação anual em quatro figuras reproduzíveis.

**Volta aos casos:** D023 influencia 1900. D001 e D003 ajudam a avaliar diversidade sob tamanho comparável.

**Hipóteses e limites:** separe efeito do caso extremo, erro de contagem e composição dos gêneros. Guarde os dados, as escolhas gráficas e o modo de gerar as tabelas.

---

# Retorne deliberadamente aos casos

![w:1080 centralizada Agregados orientam a seleção de casos; leitura próxima retorna para revisar categorias, contagens, hipóteses e limites.](../unidade_04/imagens/04_ciclo_agregados_casos.svg)

Escolha um caso típico, um contraditório e um extremo ou inesperado. Não selecione
apenas exemplos confirmatórios.

---

<!-- _class: atividade -->

# U04-A06 · Revisão por pares

**Modalidade:** pares · **Em aula:** 10 min
**Produto:** parecer e mudanças registradas

O colega deve responder:

1. qual é a unidade de análise?
2. qual denominador sustenta cada medida?
3. que caso confirma ou contradiz a leitura?
4. cada gráfico possui tabela e descrição?
5. a hipótese está formulada como provisória?

[Atividade completa no notebook](../unidade_04/04_oficina_relatorio_exploratorio.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U04-A06

**Parecer-modelo:** cada linha é um documento e a média anual usa os dois registros de cada ano. O caso D023 explica parte do salto.

**Revisão pedida:** incluir os pontos individuais, a tabela subjacente e a descrição da figura. Mostrar o valor de 1900 com e sem D023.

**Formulação revisada:** “A média sobe neste recorte de 1900. A hipótese de mudança do acervo exige outras fontes.”

---

# Retorno às duas coleções iniciais

A média 4 escondia estruturas diferentes.

Agora sabemos complementar o centro com:

- amplitude, IQR e desvio-padrão;
- histograma, boxplot e casos individuais;
- composição e denominadores;
- contexto textual;
- hipóteses alternativas;
- limites da base e das representações.

Explorar não é acumular gráficos: é aprender a fazer perguntas melhores.

---

# Síntese do percurso

- escala conceitual orienta cálculo e visualização;
- centro e dispersão respondem perguntas diferentes;
- extremo é convite à inspeção, não ordem de exclusão;
- texto contado precisa retornar ao contexto;
- gráfico é argumento com escolhas e limites;
- agregado e leitura próxima se corrigem mutuamente;
- hipótese exploratória prepara, mas não substitui, a inferência.

---

# Bilhete de saída

Complete individualmente:

> O padrão mais interessante que observei foi…

> O caso que mais mudou minha leitura foi…

> Antes de comparar grupos, ainda preciso verificar…

**Produto:** três frases para orientar a próxima etapa do projeto.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Em 1900, a média chega a 1.445 palavras. D023, com 2.100, muda a leitura desse agregado. Antes de comparar anos, preciso conferir a contagem e se a composição por gênero é equivalente.”

---

<!-- _class: referencias -->

# Referências — 1/2

- ARNOLD, T.; TILTON, L. New Data? The Role of Statistics in DH. In: GOLD, M. K.; KLEIN, L. F. (org.). *Debates in the Digital Humanities 2019*. University of Minnesota Press, 2019. https://doi.org/10.5749/j.ctvg251hk.26.
- DRUCKER, J. Humanities Approaches to Graphical Display. *Digital Humanities Quarterly*, v. 5, n. 1, 2011. https://www.digitalhumanities.org/dhq/vol/5/1/000091/000091.html.
- MANNING, C. D.; RAGHAVAN, P.; SCHÜTZE, H. *Introduction to Information Retrieval*. Cambridge University Press, 2008. https://nlp.stanford.edu/IR-book/.
- SINCLAIR, S.; ROCKWELL, G. Text Analysis and Visualization: Making Meaning Count. In: *A New Companion to Digital Humanities*. Wiley, 2015. https://doi.org/10.1002/9781118680605.ch19.

---

<!-- _class: referencias -->
<!-- _paginate: false -->

# Referências — 2/2

- STEVENS, S. S. On the Theory of Scales of Measurement. *Science*, v. 103, n. 2684, p. 677–680, 1946. https://doi.org/10.1126/science.103.2684.677.
- TUKEY, J. W. *Exploratory Data Analysis*. Reading: Addison-Wesley, 1977.
- PANDAS DEVELOPMENT TEAM. *pandas User Guide*: estatística descritiva, categóricas, agrupamento e tabelas cruzadas. https://pandas.pydata.org/docs/user_guide/.

**Documentação dos recursos visuais:** os gráficos foram reconstruídos a partir
da base fictícia por `scripts/construir_graficos_slides_unidade_04.py`; diagramas
e proveniência estão descritos em `unidade_04/imagens/README.md`.
