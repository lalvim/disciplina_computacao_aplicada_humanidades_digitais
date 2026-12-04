---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 12"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 12

## Modelos de linguagem responsáveis

**Problema orientador:** como usar modelos de linguagem como instrumentos de pesquisa sem confundir fluência com evidência, fidelidade ou decisão ética?

[Capítulo no livro](../livro/capitulos/12-modelos-linguagem/capitulo.qmd) · [Guia e notebooks](../unidade_12/README.md)

---

# Agenda

1. Compreender representações e atenção
2. Transformar tarefas em protocolos de prompt
3. Separar recuperação, geração e verificação
4. Auditar erros, citações e abstinência
5. Avaliar privacidade, risco e baselines
6. Realizar um experimento controlado

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- distinguir TF-IDF, projeção densa e embedding contextual;
- explicar atenção sem atribuir compreensão garantida ao modelo;
- registrar tarefa, prompt, configuração, versão e saída;
- avaliar recuperação separadamente da resposta;
- identificar alucinação, contradição e extrapolação;
- projetar rubrica e baseline para uma tarefa concreta;
- decidir adoção, uso condicionado ou recusa.

---

# O percurso da unidade

![w:1070 centralizada Tarefa, referência, avaliação e decisão formam um percurso no qual fluência não substitui evidência.](../unidade_12/imagens/00_percurso_responsavel.svg)

O modelo é apenas uma parte do sistema de pesquisa.

---

<!-- _class: exemplo -->

# Ambiente fictício e controlado

- **Corpus local:** dez documentos simulados, de 1901 a 1910.
- **Saídas:** seis respostas atribuídas a um modelo hipotético.
- **Rótulos:** adequada, abstinência, alucinação, contradição e extrapolação.
- **Privacidade:** nenhum dado pessoal real e nenhuma chamada a serviço externo.

Os exemplos servem para desenhar avaliação e auditoria. Não comparam produtos,
fornecedores ou modelos reais.

---

<!-- _class: exemplo -->

# Antes da teoria: uma resposta convincente

**Pergunta:** A escola fechou por falta de luz?

**Resposta simulada:**

> “Sim, a escola foi fechada.”

A frase é curta, clara e gramaticalmente correta.

<p class="pergunta">Que evidência seria necessária para aceitá-la?</p>

---

# A fonte diz o contrário

> “Bento criticou a falta de iluminação, **mas não pediu o fechamento da
> escola**.” — F006, documento fictício

| Dimensão | Julgamento |
|---|---|
| fluência | alta |
| citação declarada | F006 |
| fidelidade à fonte | baixa |
| tipo de erro | contradição |

Uma citação presente pode não sustentar a afirmação.

---

<!-- _class: atividade -->

# U12-A01 · Assistência ou delegação?

**Modalidade:** duplas · **Em aula:** 8 min
**Produto:** classificação com evidência e revisão humana

Classifiquem como assistência possível, tarefa condicionada ou delegação
inadequada:

1. busca;
2. resumo;
3. interpretação histórica;
4. decisão ética.

[Guia e notebooks da unidade](../unidade_12/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U12-A01

| Tarefa | Decisão | Condição |
|---|---|---|
| Busca | Assistência útil | Verifique se a busca cobre as fontes pertinentes. |
| Resumo | Uso condicionado | Confira as afirmações nas fontes. |
| Interpretação histórica | Apoio para levantar pistas | A equipe faz a leitura e justifica a interpretação. |
| Decisão ética | Responsabilidade humana | Pessoas e instâncias autorizadas decidem e documentam os critérios. |

---

<!-- _class: divisor -->

# 1 · Como o texto se torna representação?

## TF-IDF, vetores e transformers

---

# Representação não é o texto completo

Uma representação seleciona sinais para uma operação.

| Representação | Preserva melhor | Perde ou transforma |
|---|---|---|
| TF-IDF | termos distintivos | ordem e parte do contexto |
| projeção SVD | padrões de coocorrência | detalhes das dimensões originais |
| embedding contextual | uso no contexto aprendido | proveniência e contexto histórico total |

Toda proximidade depende da representação escolhida.

---

# TF-IDF e vetores densos preservam sinais distintos

![w:1040 centralizada Texto passa por TF-IDF e vetores, mas a interpretação precisa retornar à leitura.](../unidade_12/imagens/01_representacoes.svg)

Um vetor permite comparar documentos matematicamente; não transforma similaridade em
equivalência semântica.

---

# A mesma consulta muda de vizinhos

![w:1040 centralizada Pontos ligados comparam similaridades TF-IDF e SVD para a consulta sobre matrículas na escola noturna.](imagens/unidade_12/01_rankings_representacoes.svg)

No TF-IDF, F005 fica em primeiro porque contém “escola noturna”; na projeção local,
F002 e F006 ganham proximidade por padrões compartilhados.

---

# Projeção densa local não é embedding de transformer

Nesta unidade, o SVD:

- reduz a matriz TF-IDF a quatro dimensões;
- cria uma analogia didática de representação densa;
- usa apenas o pequeno corpus local;
- não contextualiza cada ocorrência de palavra;
- não foi pré-treinado em grande corpus.

Nomear corretamente o método faz parte da documentação.

---

# Transformers contextualizam uma sequência

Um transformer processa tokens em camadas e usa atenção para combinar informações
de diferentes posições.

Isso permite que a representação de uma palavra varie conforme o entorno.

Não implica, por si só:

- compreensão histórica;
- conhecimento verdadeiro;
- fonte recuperável;
- neutralidade cultural.

*(Vaswani et al., 2017; Devlin et al., 2019)*

---

<!-- _class: exemplo -->

# Algumas palavras pesam mais no contexto

No desenho, veja que tokens contribuem para a leitura do trecho sobre escola noturna. A espessura das ligações ajuda a comparar os pesos.

![centralizada w:1100 Os tokens matrículas, escola e noturna têm pesos didáticos de 0,60, 0,30 e 0,10 na combinação.](imagens/unidade_12/02_atencao_didatica.svg)

Os pesos do desenho foram escolhidos para explicar a conta. Em um transformer, os pesos dependem dos tokens e de seus contextos.

---

# Atenção como combinação ponderada

$$
\mathbf{c}=\sum_i \alpha_i\mathbf{v}_i,\qquad \sum_i\alpha_i=1
$$

**Em linguagem comum:** combine sinais dando pesos diferentes a cada um.

**Exemplo didático:** $0{,}60+0{,}30+0{,}10=1$; “matrículas” recebe o maior peso.

---

<!-- _class: atividade -->

# U12-A02 · Proximidade não é resposta

**Modalidade:** duplas alternando ranking e leitura · **Em aula:** 10 min
**Produto:** um acerto e um vizinho enganoso explicados

Altere a consulta, compare TF-IDF e projeção SVD, leia os documentos recuperados e
explique por que proximidade não garante resposta.

Use o notebook [Notebook da atividade](../unidade_12/01_representacoes_e_transformers.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U12-A02

**Consulta:** “matrículas na escola noturna”.

| Vizinho | O que a leitura mostra | Avaliação |
|---|---|---|
| F005, primeiro com TF-IDF | Menciona escola noturna, mas trata de orçamento. | Proximidade lexical sem resposta à consulta. |
| F002, que sobe com a projeção | O relatório registra 84 matrículas. | Fonte que sustenta a resposta. |

Teste “matrículas registradas” e compare quem aparece nos dois rankings antes de conferir as passagens.

---

<!-- _class: divisor -->

# 2 · Como tornar uma instrução auditável?

## Tarefa, prompt e sensibilidade

---

# Defina a tarefa antes de escrever o prompt

| Tarefa | Unidade de saída | Critério principal |
|---|---|---|
| classificação | rótulo por documento | concordância com protocolo |
| extração | campos + trecho | fidelidade e cobertura |
| resumo | proposições condensadas | apoio e relevância |
| pergunta-resposta | afirmações + fontes | correção e citação |

Uma rubrica comum não serve igualmente a todas as tarefas.

---

# Um prompt auditável contém condições

![w:1040 centralizada Tarefa, contexto, formato e regra de recusa compõem um prompt que pode ser registrado e avaliado.](../unidade_12/imagens/02_prompt.svg)

Além do texto do prompt, registre configuração, versão, data e todas as saídas.

---

# Compare uma pergunta vaga e um protocolo

**Vaga:**

> Quantos estudantes concluíram o curso?

**Auditável:**

> Responda apenas com os documentos fornecidos. Cite o ID após cada afirmação. Se
> o número de concluintes não constar, responda “não consta no corpus”.

A segunda formulação torna uma abstinência observável e avaliável.

---

# Ausência precisa virar instrução

Sem regra de recusa, uma pergunta pressupõe que a resposta exista.

Inclua:

- corpus permitido;
- condição de “não consta”;
- proibição de completar com conhecimento externo;
- exigência de evidência;
- tratamento de conflito entre fontes.

Abster-se adequadamente é desempenho, não fracasso.

---

# Comparação justa congela o que não está em teste

Se o objetivo é comparar dois prompts, mantenha constantes:

- amostra;
- modelo e versão;
- configuração;
- contexto recuperado;
- rubrica;
- avaliadores, quando possível.

Mude uma dimensão principal por vez.

---

<!-- _class: atividade -->

# U12-A03 · Protocolo de prompt

**Modalidade:** trio — autor, adversário e avaliador cego · **Em aula:** 10 min
**Produto:** prompt revisado e rubrica

Reescreva P02 com corpus permitido, citação e “se ausente, diga não consta”. Crie
critérios separados de fidelidade, cobertura, citação e abstinência.

Use o notebook [Notebook da atividade](../unidade_12/02_tarefas_prompting_e_sensibilidade.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U12-A03

**Prompt-modelo:** “Use apenas F002. Informe quantos estudantes concluíram o curso. Cite o trecho e o ID. Se o número estiver ausente, escreva ‘não consta em F002’.”

| Critério da rubrica | O que conferir |
|---|---|
| Fidelidade | Cada informação tem apoio na fonte. |
| Cobertura | A resposta trata de concluintes. |
| Citação | O ID e o trecho são verificáveis. |
| Abstenção | A saída declara ausência quando o documento não traz o número. |

**Resultado esperado:** “Não consta em F002.”

---

<!-- _class: divisor -->

# 3 · Recuperar, responder e verificar

## RAG local simplificado

---

<!-- _class: exemplo -->

# Siga uma pergunta até o trecho citado

Neste exemplo, queremos responder a uma pergunta com apoio em um acervo fictício.

![centralizada w:1100 A consulta pergunta quantas matrículas F002 registrou. A busca localiza o trecho com 84 matrículas e a resposta cita F002. Por fim, o leitor confere número, indicador e fonte.](imagens/unidade_12/06_busca_resposta_passos.svg)

---

# RAG combina dois sistemas

![w:1040 centralizada Consulta recupera trechos, que condicionam uma resposta cujas fontes precisam ser conferidas.](../unidade_12/imagens/03_rag.svg)

**RAG** — geração aumentada por recuperação — usa documentos recuperados para
condicionar uma resposta. A qualidade depende das duas etapas.

*(Lewis et al., 2020)*

---

# Avalie recuperação e geração separadamente

| Etapa | Pergunta de avaliação |
|---|---|
| recuperação | os documentos necessários aparecem entre os primeiros? |
| seleção de evidência | os trechos relevantes foram destacados? |
| geração | as afirmações se limitam ao contexto? |
| citação | cada fonte sustenta a afirmação associada? |
| abstinência | o sistema recusa quando falta evidência? |

Uma resposta errada pode nascer em qualquer etapa.

---

# Pergunta respondível e pergunta ausente

![w:1040 centralizada A consulta sobre matrículas recupera F009 e F002, enquanto a consulta sobre conclusão obtém pontuação lexical zero.](imagens/unidade_12/03_recuperacao_respondivel_ausente.svg)

Pontuação zero indica ausência de apoio nesta representação e neste corpus — não
ausência universal do fato.

---

<!-- _class: exemplo -->

# Direito · Compare respostas com a mesma evidência

**Pergunta:** qual excerto menciona risco de despejo ao deferir o pedido? Os dois procedimentos recebem D01 e D03.

| Procedimento | Resultado | Conferência |
|---|---|---|
| Extração | Recupera a passagem D03 | A ameaça fundamenta a concessão |
| Geração | Responde D01 | O risco é alegado pela parte e o pedido fica pendente |

**Discuta:** o sistema achou uma fonte relevante. Em que ponto da avaliação a resposta deve ser reprovada?

[Respostas e rubrica para as quatro perguntas](../livro/capitulos/15-aplicacoes/capitulo.qmd#direito-comparar-respostas)

---

<!-- _class: gabarito -->

# Gabarito · Leitura do caso

**Falha na geração e na verificação da evidência.** D01 foi recuperado e trata de risco de despejo, mas registra a alegação da parte e deixa o pedido pendente.

A pergunta pede o fundamento do deferimento. D03 sustenta a resposta. A rubrica deve reprovar a atribuição ao juízo com base em D01.

---

# Uma citação deve sustentar uma afirmação específica

“A escola fechou por falta de luz (F006)” tem citação, mas contradiz a fonte.

Verifique afirmação por afirmação:

1. qual proposição está sendo feita?
2. qual trecho é citado?
3. o trecho confirma, contradiz ou não aborda a proposição?
4. há qualificador ou negação omitida?

---

# Onde o RAG pode falhar?

```text
consulta → representação → ranking → corte k → trechos
        → instrução → resposta → citação → verificação
```

Documente cada etapa. “Usamos RAG” não identifica o mecanismo nem permite reproduzir
o resultado.

---

<!-- _class: atividade -->

# U12-A04 · Falhas do RAG

**Modalidade:** dupla — recuperador e verificador · **Em aula:** 10 min
**Produto:** três consultas, evidências e decisões

Teste uma pergunta respondível, uma ambígua e uma ausente. Escreva resposta
extrativa ou abstinência e confira cada afirmação contra os trechos.

Use o notebook [Notebook da atividade](../unidade_12/03_recuperacao_aumentada_por_documentos.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U12-A04

| Tipo de consulta | Exemplo | Resposta e conferência |
|---|---|---|
| Respondível | Quantas matrículas há em F002? | 84 matrículas. Cite o trecho. |
| Ambígua | Quantas pessoas frequentaram a escola? | Esclareça o ano e se a pergunta é sobre matrícula ou presença. |
| Ausente | Quantos concluíram o curso em F002? | “Não consta.” A fonte informa matrículas. |

Confira cada afirmação na passagem citada.

---

<!-- _class: divisor -->

# 4 · Avaliação responsável

## Erros, baselines e privacidade

---

# Erros diferentes pedem correções diferentes

| Rótulo | Definição | Exemplo simulado |
|---|---|---|
| alucinação | conteúdo sem apoio | “60 concluíram” |
| contradição | conflito com a fonte | “a escola fechou” |
| extrapolação | vai além da evidência | “perseguição política” |
| abstinência adequada | reconhece ausência | “não informa público” |

Não agrupe tudo sob “resposta ruim”.

---

# Como vamos auditar as seis respostas?

As respostas P01 a P06 foram preparadas para o exercício com base em um
acervo fictício. Nenhum modelo foi executado para produzi-las.

1. Leia o pedido e a resposta simulada.
2. Confira no documento o que ele afirma e quais dados ele traz.
3. Classifique a resposta pelo que a fonte permite afirmar.

**Veja P02.** A pergunta pede o número de concluintes. F002 informa
matrículas. A resposta simulada diz “60 concluíram”. Como o número
de concluintes não consta em F002, classificamos a resposta como alucinação.

---

# Seis saídas, cinco situações

![w:1040 centralizada Seis cartões mostram duas saídas adequadas, uma abstinência adequada, uma alucinação, uma contradição e uma extrapolação.](imagens/unidade_12/04_auditoria_saidas.svg)

A amostra é pequena e didática. Ela serve para praticar auditoria, não para estimar
desempenho de um modelo real.

---

# Taxa apoiada resume um critério explícito

![bg right:43% contain A auditoria mostra três saídas apoiadas entre seis respostas simuladas.](imagens/unidade_12/04_auditoria_saidas.svg)

$$
\text{Taxa apoiada}=\frac{\text{adequadas + abstinências adequadas}}{n}
$$

**Em linguagem comum:** conte respostas sustentadas ou recusas corretas e divida
pelo total avaliado.

**Exemplo:** $(2+1)/6=0{,}50$, ou **50%**.

---

# Uma rubrica separa dimensões

| Dimensão | Pergunta |
|---|---|
| fidelidade | todas as afirmações têm apoio? |
| cobertura | pontos necessários foram incluídos? |
| citação | o ID e o trecho estão corretos? |
| abstinência | ausência foi reconhecida? |
| utilidade | a saída auxilia a tarefa definida? |
| dano | qual consequência teria o erro? |

Evite uma única nota de “qualidade”.

---

# Privacidade começa antes do envio

![w:1040 centralizada Fluxo verifica sensibilidade, possibilidade de processamento local, termos, minimização e revisão antes do envio.](imagens/unidade_12/05_fluxo_privacidade.svg)

Se proteção, finalidade e autorização não puderem ser demonstradas, não enviar é
uma decisão válida.

---

# Minimização reduz exposição

Pergunte se é possível:

- processar localmente;
- enviar apenas o trecho necessário;
- remover identificadores;
- substituir dados reais por exemplos sintéticos;
- agregar ou mascarar campos;
- limitar retenção e acesso;
- registrar exatamente o que foi transmitido.

Anonimização não é automática nem garantia absoluta.

---

# Documentação acompanha o sistema

Registre, quando aplicável:

- finalidade e usos fora de escopo;
- versão e data;
- dados e configuração;
- grupos, idiomas e domínios avaliados;
- métricas e exemplos de falha;
- supervisão humana;
- limitações conhecidas.

Model cards são uma referência para estruturar esse relato. *(Mitchell et al., 2019)*

---

<!-- _class: atividade -->

# U12-A05 · Auditoria de seis saídas

**Modalidade:** avaliação independente e adjudicação em trio · **Em aula:** 12 min
**Produto:** rótulos revisados, taxa apoiada e matriz de risco

Confiram cada saída no corpus, identifiquem o erro de maior dano e preencham a
matriz de risco antes de qualquer envio.

Use o notebook [Notebook da atividade](../unidade_12/04_avaliacao_alucinacao_e_privacidade.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U12-A05

| Saída | Veredito | Evidência |
|---|---|---|
| P01 | Adequada | F002 sustenta o número de matrículas e a composição. |
| P02 | Número inventado | F002 não informa concluintes. |
| P03 | Contradição | F006 diz que Bento não pediu o fechamento. |
| P04 | Adequada | F005 sustenta os valores de orçamento. |
| P05 | Abstenção adequada | F004 não informa o público presente. |
| P06 | Extrapolação | A narrativa acrescenta afirmações sem apoio no corpus. |

**Taxa apoiada:** (2 adequadas + 1 abstenção adequada) ÷ 6 = **50%**. Priorize a revisão de P03 antes de publicar e avalie arquivos restritos em ambiente autorizado.

---

<!-- _class: divisor -->

# 5 · Oficina

## Experimento controlado com modelo de linguagem

---

# Congele o experimento antes de ver as saídas

| Elemento | Registro mínimo |
|---|---|
| tarefa | entrada, unidade e saída esperada |
| amostra | casos e forma de seleção |
| baseline | método simples comparável |
| protocolo | prompt, contexto e configuração |
| avaliação | rubrica, avaliador e adjudicação |
| risco | dados enviados e consequência do erro |

Pré-registro reduz a tentação de escolher apenas bons exemplos.

---

<!-- _class: atividade -->

# U12-A06 · Incremento cumulativo

**Modalidade:** projeto individual ou grupo do projeto · **Em aula:** 40 min
**Produto:** seção de experimento ou não adoção fundamentada

Registre modelo e versão quando houver, prompts, dados enviados, baseline, amostra,
erros, custos e decisão. Atualize o mesmo relatório-notebook.

[Guia e notebooks da unidade](../unidade_12/README.md)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U12-A06

**Exemplo de entrega.**

**Experimento-modelo:** fixe 20 perguntas, as fontes permitidas e a rubrica. Compare busca lexical e procedimento em teste, com versão, prompt e entradas registrados.

**Avaliação:** inclua perguntas ausentes, anote erros, tempo e custo. Confira que passagem sustenta cada resposta.

**Decisão:** empregue o procedimento na triagem com revisão humana se os critérios definidos forem atingidos. Registre as condições de interrupção.

---

# Não adoção pode ser o resultado responsável

Considere não usar quando:

- o corpus é sigiloso ou restrito;
- não há base ou autorização para envio;
- a tarefa exige precisão incompatível com os erros;
- o baseline simples é suficiente;
- não há capacidade de revisão;
- custo e dependência excedem o benefício.

Registre a alternativa adotada.

---

# Retorno ao exemplo inicial

**Saída simulada:** “a escola foi fechada.”  
**Fonte F006:** “não pediu o fechamento.”

O caso passa por todo o protocolo:

1. isolar a afirmação;
2. conferir a citação;
3. rotular contradição;
4. avaliar gravidade;
5. corrigir tarefa e regra de evidência;
6. decidir se o uso permanece aceitável.

---

<!-- _class: atividade -->

# Saída · Uma condição de uso

**Modalidade:** individual · **Tempo:** 5 minutos  
**Produto:** decisão provisória em quatro linhas

Para uma tarefa do seu projeto, registre:

1. o benefício esperado;
2. o baseline de comparação;
3. o erro inaceitável;
4. a condição que faria você interromper o uso.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Quero localizar passagens sobre matrícula com menos leitura inicial. Compararei com a busca lexical. Uma citação que inverte o sentido da fonte é inaceitável. Interromperei o uso se o erro persistir quando a fonte estiver disponível.”

---

# Referências — 1/2

- VASWANI, A. et al. Attention Is All You Need. *NeurIPS*, 2017.
  <https://arxiv.org/abs/1706.03762>
- DEVLIN, J. et al. BERT: Pre-training of Deep Bidirectional Transformers for
  Language Understanding. *NAACL-HLT*, 2019. <https://aclanthology.org/N19-1423/>
- LEWIS, P. et al. Retrieval-Augmented Generation for Knowledge-Intensive NLP
  Tasks. *NeurIPS*, 2020. <https://arxiv.org/abs/2005.11401>
- BENDER, E. M. et al. On the Dangers of Stochastic Parrots. *FAccT*, 2021.
  <https://doi.org/10.1145/3442188.3445922>

---

# Referências — 2/2

- LIANG, P. et al. Holistic Evaluation of Language Models. *TMLR*, 2023.
  <https://openreview.net/forum?id=iO4LZibEqW>
- MITCHELL, M. et al. Model Cards for Model Reporting. *FAT\**, 2019.
  <https://doi.org/10.1145/3287560.3287596>
- NIST. *Artificial Intelligence Risk Management Framework: Generative AI
  Profile*. NIST AI 600-1, 2024. <https://doi.org/10.6028/NIST.AI.600-1>
- Corpus e saídas desta apresentação são **inteiramente fictícios**. Nenhuma
  figura avalia modelo, serviço ou fornecedor real.
