---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 5"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 5

## Comparação quantitativa e textual

**Problema orientador:** como verificar se grupos, períodos ou documentos apresentam diferenças relevantes?

[Capítulo no livro](../livro/capitulos/05-comparacao/capitulo.qmd) · [Guia e notebooks](../unidade_05/README.md)

---

# Agenda

1. Estimar magnitude e tamanho de efeito
2. Avaliar sensibilidade e relevância
3. Situar bootstrap, intervalos e permutação
4. Representar documentos como vetores
5. Comparar vocabulário, perfis e versões
6. Construir uma análise comparativa defensável

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- declarar unidades, grupos e quantidade de interesse;
- distinguir diferença bruta, relativa e padronizada;
- interpretar intervalo e valor de *p* sem atalhos binários;
- construir matriz documento-termo e TF-IDF;
- comparar Jaccard, cosseno e distância de edição;
- realizar análise de sensibilidade;
- retornar aos documentos e limitar a conclusão.

---

# Dois percursos, a mesma exigência

![w:1110 centralizada Seis etapas ligam pergunta, estimativa, incerteza, representação textual, comparação e interpretação, com retorno às decisões.](../unidade_05/imagens/00_percurso_comparacao.svg)

Toda medida precisa retornar aos casos e ao contexto.

---

<!-- _class: exemplo -->

# Bases fictícias usadas nas comparações

- [`documentos.csv`](../unidade_05/dados/documentos.csv): 24 documentos simulados, 1890–1901, com Capital e Interior.
- [`documentos_comparacao.csv`](../unidade_05/dados/documentos_comparacao.csv): 12 documentos com uma segunda versão textual.
- [`versoes_textuais.csv`](../unidade_05/dados/versoes_textuais.csv): seis pares ligados por identificador.
- **Finalidade:** comparar grupos, reamostrar, permutar e medir proximidade textual.

Um caso extremo e diferenças entre versões foram inseridos deliberadamente. Não há
inferência sobre grupos, autores ou textos reais.

---

<!-- _class: exemplo -->

# Documentos e versões de comparação

<div class="duas-colunas">

<div>

### [`documentos.csv`](../unidade_05/dados/documentos.csv)

| id | ano | local | tema | palavras |
|---|---:|---|---|---:|
| D001 | 1890 | Capital | educação | 320 |
| D002 | 1891 | Capital | trabalho | 367 |
| D003 | 1892 | Capital | progresso | 414 |

Cada linha representa um documento; cinco das nove colunas são mostradas.

</div>

<div>

### [`documentos_comparacao.csv`](../unidade_05/dados/documentos_comparacao.csv)

| id | texto | texto_comparacao |
|---|---|---|
| D001 | “A escola noturna…” | “A escola noturna… A direção argumenta…” |
| D002 | “O trabalho nas oficinas…” | “O trabalho… A notícia descreve…” |

Cada linha mantém o documento e acrescenta uma versão para comparação.

</div>

</div>

---

<!-- _class: exemplo -->

# Pares de versões textuais

### [`versoes_textuais.csv`](../unidade_05/dados/versoes_textuais.csv)

| id_versao | id_documento | tipo_versao | texto |
|---|---|---|---|
| V001 | D001 | transcrição A | “A escola noturna amplia a instrução pública.” |
| V002 | D001 | transcrição B | “A escola noturna amplia instrução pública.” |
| V003 | D002 | OCR bruto | “O trabalho nas oficinas reune jornada salario…” |

Cada linha representa uma versão. `id_documento` permite reunir as versões do mesmo
documento sem tratá-las como documentos independentes.

---

<!-- _class: exemplo -->

# Antes da teoria: a diferença mudou

Na base fictícia, a extensão média dos documentos é:

| Especificação | Capital − Interior |
|---|---:|
| todos os 24 documentos | −203,17 palavras |
| sem o caso extremo D023 | −85,27 palavras |

> Qual das duas diferenças representa melhor a comparação?

Não podemos responder apenas escolhendo o número que mais nos agrada.

---

# Comparar exige retornar aos casos

<div class="duas-colunas">

<div>

![w:570 centralizada Dois conjuntos passam por distribuições e incerteza; textos passam por conjuntos, vetores e alinhamento; ambos retornam aos documentos.](../unidade_05/imagens/00_abertura_conceitual.png)

<p class="fonte">Ilustração conceitual; não constitui evidência histórica.</p>

</div>

<div>

Precisamos saber:

- o que está sendo comparado;
- como a diferença foi medida;
- quão sensível ela é;
- que incerteza é pertinente;
- quais documentos a produziram;
- por que ela importa.

</div>

</div>

---

<!-- _class: atividade -->

# U05-A01 · Diagnóstico inicial

**Modalidade:** individual · **Em aula:** 8 min
**Produto:** cinco respostas para revisão ao final

- Quando uma diferença de médias é historicamente importante?
- Um intervalo de confiança contém 95% dos dados?
- O valor de *p* é a probabilidade de a hipótese nula ser verdadeira?
- Textos com as mesmas palavras são equivalentes?
- Que hipótese exploratória da Unidade 4 você compararia?

[Atividade completa no notebook](../unidade_05/00_guia_da_unidade.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U05-A01

A magnitude ganha sentido na escala e no contexto histórico. Examine a distribuição e o efeito de casos influentes.

O intervalo de confiança trata da incerteza da estimativa. O valor de *p* mede quão extremo foi o resultado sob a referência nula adotada.

Textos com o mesmo vocabulário podem empregar palavras em ordens e sentidos distintos. Uma hipótese testável é comparar a extensão dos documentos de dois locais.

---

<!-- _class: divisor -->

# 1 · Quanto os grupos diferem?

## Estimativa antes de teste

---

<!-- _class: exemplo -->

# Compare somente unidades compatíveis

Nesta base:

- cada linha representa um documento;
- `local` define Capital e Interior;
- `palavras` representa extensão simulada;
- `tema == educação` define uma condição documental.

Média de palavras, mediana de palavras e proporção de documentos com tema
educação respondem a perguntas diferentes.

---

# Observe as distribuições

![w:1040 centralizada Pontos mostram extensões de Capital e Interior; linhas verticais marcam as médias, e um valor do Interior está afastado.](imagens/unidade_05/01_estimativas_grupos.svg)

Capital tem média 600; Interior, 803,17. A sobreposição e D023 não aparecem em
uma simples tabela de médias.

---

# Média, mediana e proporção

| Medida | Pergunta |
|---|---|
| diferença de médias | quanto diferem as extensões médias? |
| diferença de medianas | quanto diferem as posições centrais resistentes? |
| diferença de proporções | quantos pontos percentuais separam as condições? |

“Proporção de documentos com tema educação” não mede a extensão dedicada à
educação em cada texto.

---

# Diferença absoluta e relativa

![bg right:40% contain Duas distribuições mostram as médias usadas na diferença relativa entre Capital e Interior.](imagens/unidade_05/01_estimativas_grupos.svg)

Tomando $B$ como referência:

$$
\Delta_{rel}=\frac{\hat{\theta}_A-\hat{\theta}_B}{\hat{\theta}_B}
$$

A diferença relativa:

- muda se a referência for invertida;
- torna-se instável perto de zero;
- pode esconder a unidade substantiva;
- deve acompanhar, não substituir, a diferença absoluta.

**Exemplo:** tomando Interior como referência,
$\Delta_{rel}=-203{,}17/803{,}17\approx-25{,}3\%$.

---

# Uma diferença padronizada

![bg right:40% contain Duas distribuições permitem comparar a distância entre médias com a dispersão interna.](imagens/unidade_05/01_estimativas_grupos.svg)

$$
d=\frac{\bar{x}_A-\bar{x}_B}{s_p}
$$

$$
s_p=\sqrt{\frac{(n_A-1)s_A^2+(n_B-1)s_B^2}{n_A+n_B-2}}
$$

Na base, $d\approx-0{,}555$: a diferença equivale a pouco mais de meio
desvio-padrão combinado, no sentido Capital − Interior.

Rótulos universais de “pequeno” ou “grande” não substituem contexto.

---

<!-- _class: exemplo -->

# Sensibilidade ao caso D023

| Especificação | Diferença média |
|---|---:|
| principal: todos os registros | −203,17 |
| alternativa: sem D023 | −85,27 |

A direção permanece, mas a magnitude cai aproximadamente 58%.

Isso não autoriza excluir D023. Obriga a verificar sua origem, sua pertinência e
o significado de `palavras`.

---

<!-- _class: atividade -->

# U05-A02 · Quadro de estimativas

**Modalidade:** individual + revisão em dupla · **Em aula:** 12 min
**Produto:** comparação descritiva argumentada

Escolha grupos e quantidade; apresente distribuição e duas medidas; calcule
diferença absoluta e, se defensável, relativa ou padronizada; inspecione dois
casos; escreva significado, relevância e limite.

[Atividade completa no notebook](../unidade_05/01_estimativas_e_tamanhos_de_efeito.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U05-A02

**Unidade:** documento. **Medida:** extensão em palavras.

| Quantidade | Resultado |
|---|---:|
| Média no Interior | 803,17 palavras |
| Média na Capital | 600 palavras |
| Diferença Interior − Capital | 203,17 palavras |
| Diferença relativa à Capital | +33,9% |

Compare também as medianas, releia D023 e um caso central e recalcule sem o extremo. O contraste descreve a coleção e pede contexto para interpretação histórica.

---

<!-- _class: divisor -->

# 2 · Que incerteza acompanha a estimativa?

## O desenho vem antes do intervalo

---

<!-- _class: exemplo -->

# Três bases, três interpretações

| Origem dos dados | O que a incerteza amostral alcança? |
|---|---|
| amostra probabilística | pode quantificar parte da variação para a população |
| corpus completo da pergunta | a diferença do corpus já foi observada |
| coleção de conveniência | reamostragem herda a seleção disponível |

Intervalo não corrige erro de medição, cobertura desigual ou categorias ruins.

---

<!-- _class: exemplo -->

# No bootstrap, um caso sorteado pode voltar

Treine a operação com um grupo de três documentos. Cada sorteio devolve o documento à lista de candidatos.

![centralizada w:1100 Uma amostra de três documentos gera duas reamostras de três posições. A primeira repete A e a segunda repete C. As médias são diferentes.](imagens/unidade_05/07_bootstrap_com_reposicao.svg)

---

# Bootstrap: reamostrar o observado

![centralizada w:780 Uma amostra produz reamostras com reposição e uma distribuição bootstrap](../unidade_05/imagens/02_fluxo_bootstrap.svg)

Em cada repetição, sorteamos **com reposição** dentro dos grupos. Se a reamostra da Capital tem média de 533 palavras e a do Interior, de 780, a diferença é de aproximadamente −247 palavras.

---

# Distribuição bootstrap

![w:1030 centralizada Histograma de quatro mil diferenças bootstrap com linha para a diferença observada.](imagens/unidade_05/02_distribuicao_bootstrap.svg)

Não são 4.000 novos passados. São variações produzidas pela regra de reamostragem
sobre os dados observados.

---

# Intervalo percentil introdutório

![bg right:40% contain A distribuição bootstrap marca os percentis de 2,5 e 97,5 por cento.](imagens/unidade_05/02_distribuicao_bootstrap.svg)

$$
IC_{95\%}=\left[Q_{0{,}025}(\Delta_b),Q_{0{,}975}(\Delta_b)\right]
$$

No exemplo, aproximadamente:

$$
IC_{95\%}=[-505{,}13;\ 49{,}00]
$$

Valores negativos e positivos são compatíveis com o procedimento. O intervalo é
amplo em relação à estimativa.

---

<!-- _class: exemplo -->

# Na permutação, mudam os rótulos

Considere quatro textos. Na simulação de referência, mantenha seus tamanhos e permita trocar os rótulos de local.

![centralizada w:1100 Os mesmos quatro tamanhos de 400, 600, 800 e mil palavras são redistribuídos entre os dois locais. A diferença de médias muda de menos 400 para menos 200 palavras.](imagens/unidade_05/08_permutar_rotulos.svg)

---

# Permutação: um modelo nulo explícito

Hipótese didática: sob $H_0$, os rótulos Capital e Interior são intercambiáveis.

Procedimento:

1. manter os valores e tamanhos dos grupos;
2. embaralhar os rótulos;
3. recalcular a diferença;
4. repetir muitas vezes;
5. localizar o observado na distribuição nula.

A intercambiabilidade precisa ser defensável no desenho, não apenas programável.

---

# Valor de *p* com correção finita

![bg right:40% contain A distribuição de permutação destaca resultados tão ou mais extremos que o observado.](imagens/unidade_05/03_distribuicao_permutacao.svg)

$$
p=\frac{1+\sum_{m=1}^{M}\mathbf{1}(|T_m|\ge|T_{obs}|)}{M+1}
$$

O valor informa a proporção de resultados simulados tão ou mais extremos que o
observado, sob $H_0$ e o procedimento especificado.

Ele não informa a probabilidade de $H_0$ ser verdadeira.

**Exemplo:** se 47 de 1.000 permutações são tão extremas,
$p=(1+47)/(1000+1)\approx0{,}048$.

---

<!-- _class: atividade -->

# U05-A03 · Ficha inferencial

**Modalidade:** duplas · **Em aula:** 14 min
**Produto:** interpretação inferencial limitada

Declare população-alvo e seleção; informe estimativa, intervalo e efeito;
formule $H_0$; interprete *p* sem decisão binária; indique duas incertezas não
representadas; escreva quando não aplicaria inferência amostral.

[Atividade completa no notebook](../unidade_05/02_incerteza_e_testes_de_hipotese.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U05-A03

**Capital − Interior:** −203,17 palavras por documento. No exercício, o intervalo percentil de 95% vai de −505,13 a 49,00 palavras por documento.

**Referência nula:** os rótulos de local são permutáveis para a comparação. Com *p* ≈ 0,198 no exercício, diferenças tão extremas aparecem com frequência apreciável nessa referência.

**Limite:** seleção do corpus e comparabilidade dos gêneros ficam fora dessa incerteza. Num acervo de conveniência, trate a inferência sobre uma população maior como dependente de um desenho adicional.

---

<!-- _class: divisor -->

# 3 · Como um documento se torna comparável?

## Representação vetorial e suas perdas

---

# Do documento à matriz

![w:1110 centralizada Documentos passam por normalização e tokens, formam vocabulário e matriz documento-termo; ordem e sintaxe são perdidas.](../unidade_05/imagens/03_fluxo_matriz_documento_termo.svg)

Preserve texto e identificador para poder retornar à fonte.

---

# Matriz documento-termo

![bg right:42% contain Uma matriz colore células conforme a frequência de cada termo em cada documento.](imagens/unidade_05/04_matriz_documento_termo.svg)

Se $c(t,d)$ é a contagem do termo $t$ no documento $d$:

$$
X_{d,t}=c(t,d)
$$

- linhas: documentos;
- colunas: termos do vocabulário;
- células: frequências;
- zero: ausência segundo as regras adotadas.

Zero não significa irrelevância histórica.

**Exemplo:** $X_{D01,\,escola}=3$ indica três ocorrências de “escola” em D01.

---

# Um recorte da matriz

![w:1060 centralizada Mapa de calor mostra oito documentos e doze termos; a intensidade corresponde às contagens.](imagens/unidade_05/04_matriz_documento_termo.svg)

A figura revela padrões de presença e repetição, mas os valores exatos precisam
continuar disponíveis em tabela.

---

# Frequência documental e IDF

![bg right:40% contain O diagrama mostra frequência no documento, raridade na coleção e combinação no TF-IDF.](../unidade_05/imagens/03_anatomia_tfidf.svg)

$$
df(t)=\sum_{d=1}^{N}\mathbf{1}(X_{d,t}>0)
$$

Convenção suavizada usada na unidade:

$$
idf(t)=\log\!\left(\frac{N+1}{df(t)+1}\right)+1
$$

Termos presentes em muitos documentos recebem IDF menor.

**Exemplo:** com $N=6$ e $df(t)=2$,
$idf(t)=\log(7/3)+1\approx1{,}85$.

---

# TF-IDF combina frequência e raridade

$$
tfidf(t,d)=X_{d,t}\times idf(t)
$$

**Exemplo:** frequência 3 e IDF 1,85 produzem peso
$3\times1{,}85=5{,}55$.

![w:760 centralizada TF mede frequência no documento, IDF mede raridade na coleção e o produto gera peso.](../unidade_05/imagens/03_anatomia_tfidf.svg)

Peso alto não prova centralidade temática ou importância histórica.

<p class="fonte">Manning, Raghavan e Schütze (2008).</p>

---

<!-- _class: exemplo -->

# Quatro representações de um mesmo trecho

Em T022, acompanhe as colunas escolhidas *escola*, *ensino* e *teatro*.

| Representação | Unidade | O que o vetor guarda |
|---|---|---|
| One-hot | Ocorrência | *Escola* → `[1, 0, 0]` |
| Saco de palavras | Trecho | Contagens `[1, 2, 1]` |
| TF-IDF | Trecho | Contagem ponderada pela raridade no corpus |
| Embedding | Trecho | Coordenadas aprendidas, sem uma coluna por termo |

[Compare os vizinhos das quatro representações](../livro/capitulos/05-comparacao/capitulo.qmd#comparar-representacoes-textuais) · [Trechos T009, T022 e T099](../livro/capitulos/09-agrupamentos/dados/documentos_temas.csv)

---

<!-- _class: divisor -->

# 4 · Em que sentido dois textos são semelhantes?

## A métrica responde à representação escolhida

---

# Jaccard: vocabulário compartilhado

![bg right:38% contain Um diagrama compara interseção e união para escolher uma métrica de similaridade.](../unidade_05/imagens/04_escolha_metrica.svg)

$$
J(A,B)=\frac{|A\cap B|}{|A\cup B|}
$$

Se $A=\{escola,trabalho\}$ e $B=\{escola,progresso\}$:

$$
J(A,B)=\frac{1}{3}\approx0{,}333
$$

Repetir `escola` dez vezes não muda Jaccard nesta definição.

---

<!-- _class: exemplo -->

# Cada célula compara um par de documentos

Cruze uma linha e uma coluna. O par D001–D009 tem dissimilaridade 0,250, o mesmo valor que D009–D001.

![centralizada w:1100 A matriz compara os mesmos quatro documentos em linhas e colunas. A diagonal é zero e cada par aparece duas vezes.](../livro/capitulos/05-comparacao/imagens/dissimilaridade-documentos.png)

Para preencher uma célula, calcule 1 menos a similaridade do par. Na diagonal, cada documento é comparado consigo mesmo.

---

<!-- _class: exemplo -->

# Da semelhança à matriz de dissimilaridade

O **cosseno** mede o alinhamento entre dois vetores. Vetores não nulos na mesma direção têm cosseno 1.

Para uma matriz de dissimilaridade, calcule **1 − cosseno** para cada par. Leia a linha como documento de partida e a coluna como documento comparado. A matriz é simétrica e a diagonal é zero.

**Pergunta:** se o vizinho mais próximo mudar quando usamos embeddings, o que você procuraria nos trechos?

[Matriz com os pares de documentos](../livro/capitulos/05-comparacao/capitulo.qmd#matriz-dissimilaridade)

---

# Rankings divergentes são informação

| Métrica | Valoriza |
|---|---|
| Jaccard | presença de termos compartilhados |
| cosseno de contagens | perfil de repetição |
| cosseno TF-IDF | perfil ponderado por raridade |

Se um par sobe apenas com TF-IDF, inspecione quais termos raros produzem a
aproximação. Não esconda a divergência escolhendo uma única classificação.

---

# Vizinhos precisam ser lidos

![w:1080 centralizada Um documento liga-se a vizinhos encontrados por três métricas, incluindo um caso de ranking divergente.](../unidade_05/imagens/04_vizinhos_documentais.svg)

Leia texto, gênero, período, extensão e origem antes de chamar documentos de
semelhantes.

---

<!-- _class: exemplo -->

# Uma edição transforma uma versão em outra

Compare a passagem “a escola abre” com “a escola reabre hoje”. Veja o que mudou na ordem dos tokens.

![centralizada w:1100 A frase a escola abre vira a escola reabre após uma substituição e a escola reabre hoje após uma inserção. A distância mínima é dois.](imagens/unidade_05/09_distancia_edicao_passos.svg)

---

# Para versões, ordem importa

![bg right:40% contain Uma sequência de inserções, exclusões e substituições transforma uma versão textual em outra.](../unidade_05/imagens/04_distancia_edicao.svg)

A distância de Levenshtein calcula o menor número de operações:

$$
D_{i,j}=\min\begin{cases}
D_{i-1,j}+1 & \mathrm{del}\\
D_{i,j-1}+1 & \mathrm{ins}\\
D_{i-1,j-1}+\mathbf{1}(a_i\neq b_j) & \mathrm{sub}
\end{cases}
$$

A unidade pode ser caractere ou token. Declare também qualquer normalização por
comprimento.

**Exemplo:** `a escola abre` → `a escola reabre hoje` custa uma substituição e uma inserção. A distância em tokens é 2.

---

<!-- _class: exemplo -->

# Comparar duas transcrições

| Versão | Texto |
|---|---|
| A | “A escola noturna amplia **a** instrução pública.” |
| B | “A escola noturna amplia instrução pública.” |

Distância pequena descreve esforço de transformação. Para decidir se a omissão é
irrelevante, editorial ou interpretativamente importante, volte à imagem e ao
protocolo de transcrição.

---

<!-- _class: atividade -->

# U05-A05 · Relatório de pares

**Modalidade:** trios · **Em aula:** 14 min
**Produto:** comparação métrica acompanhada de leitura próxima

Escolha consulta e candidatos; calcule Jaccard e dois cossenos; identifique uma
concordância e uma divergência entre rankings; leia documentos e metadados;
compare versões por edição; justifique a métrica principal.

[Atividade completa no notebook](../unidade_05/04_similaridade_documentos_e_versoes.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U05-A05

**Consulta D001.** A pontuação de cada candidato depende da representação e da medida.

| Candidato | Jaccard | Cosseno de contagens | Cosseno TF-IDF |
|---|---:|---:|---:|
| D009 | 0,647 | 0,790 | 0,750 |
| D004 | 0,528 | 0,691 | 0,674 |
| D005 | 0,500 | 0,723 | 0,664 |

D009 lidera nas três medidas. D004 e D005 trocam de posição. Releia os trechos para saber que vocabulário explica a diferença.

**Cotejo de versões:** V005 e V006 (D003) têm distância de três edições na tokenização do notebook. Confira as operações no texto preservando a ordem.

---

<!-- _class: divisor -->

# 5 · Oficina: análise comparativa

## Um resultado principal, uma alternativa e casos

---

<!-- _class: atividade -->

# U05-A06 · Produto da oficina

**Modalidade:** individual + pares + revisão · **Em aula:** 42 min
**Produto:** análise comparativa curta

Inclua pergunta e contexto, comparabilidade, especificação principal, resultado,
alternativa de sensibilidade, três casos, relevância, limites e reprodução.

O percurso pode ser quantitativo, textual ou combinado.

[Atividade completa no notebook](../unidade_05/05_oficina_analise_comparativa.ipynb)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U05-A06

**Exemplo de entrega.**

**Análise-modelo:** compare a extensão de Capital e Interior na coleção. Declare a unidade documental e apresente médias, medianas e distribuições.

**Sensibilidade:** contraste a diferença com e sem D023. Releia esse caso e um documento central de cada grupo.

**Conclusão:** informe magnitude e dependência da especificação. Explique o que seria necessário para extrapolar a outros jornais. Indique dados, filtros e código usados.

---

# Sensibilidade pergunta “depende de quê?”

Compare uma alternativa plausível:

- média × mediana;
- todos os casos × exclusão substantivamente justificada;
- diferença bruta × padronizada;
- Jaccard × cosseno;
- contagens × TF-IDF;
- caracteres × tokens.

Registre o que permanece, o que muda e se a conclusão depende da escolha.

---

# Retorno ao exemplo inicial

A diferença de −203,17 não era “falsa”; era sensível a D023.

Uma leitura defensável relata:

- a diferença observada e sua unidade;
- a queda para −85,27 sem o caso;
- o motivo para manter e examinar D023;
- o intervalo amplo e o desenho didático;
- a relevância — ou irrelevância — substantiva de extensão textual;
- limites da coleção fictícia.

---

# Bilhete de saída

Complete individualmente:

> Minha comparação principal responde…

> O resultado mais sensível à escolha de método é…

> O caso que preciso reler antes de concluir é…

**Produto:** três frases para orientar a revisão da análise comparativa.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Minha comparação examina a extensão de documentos da Capital e do Interior. O contraste de médias é sensível à presença de D023. Antes de concluir, vou reler esse caso e verificar a contagem e o gênero atribuídos.”

---

<!-- _class: referencias -->

# Referências — 1/2

- EFRON, B.; TIBSHIRANI, R. J. *An Introduction to the Bootstrap*. Chapman & Hall/CRC, 1993. https://doi.org/10.1201/9780429246593.
- LEVENSHTEIN, V. I. Binary Codes Capable of Correcting Deletions, Insertions and Reversals. *Soviet Physics Doklady*, v. 10, n. 8, p. 707–710, 1966.
- MANNING, C. D.; RAGHAVAN, P.; SCHÜTZE, H. *Introduction to Information Retrieval*. Cambridge University Press, 2008. https://nlp.stanford.edu/IR-book/.
- WASSERSTEIN, R. L.; LAZAR, N. A. The ASA Statement on p-Values: Context, Process, and Purpose. *The American Statistician*, v. 70, n. 2, p. 129–133, 2016. https://doi.org/10.1080/00031305.2016.1154108.
- WASSERSTEIN, R. L.; SCHIRM, A. L.; LAZAR, N. A. Moving to a World Beyond “p < 0.05”. *The American Statistician*, v. 73, supl. 1, p. 1–19, 2019. https://doi.org/10.1080/00031305.2019.1583913.

---

<!-- _class: referencias -->
<!-- _paginate: false -->

# Referências — 2/2

- D'IGNAZIO, C.; KLEIN, L. F. *Data Feminism*. MIT Press, 2020. https://data-feminism.mitpress.mit.edu/.
- DRUCKER, J. Humanities Approaches to Graphical Display. *Digital Humanities Quarterly*, v. 5, n. 1, 2011. https://digitalhumanities.org/dhq/vol/5/1/000091/000091.html.
- JOCKERS, M. L. *Macroanalysis: Digital Methods and Literary History*. University of Illinois Press, 2013.
- UNDERWOOD, T. *Distant Horizons: Digital Evidence and Literary Change*. University of Chicago Press, 2019.
- AMERICAN STATISTICAL ASSOCIATION. *Task Force Statement on Statistical Significance and Replicability*. 2021. https://magazine.amstat.org/blog/2021/08/01/task-force-statement-p-value/.

**Gráficos calculados:** reconstruídos por
`scripts/construir_graficos_slides_unidade_05.py` a partir dos dados fictícios.
