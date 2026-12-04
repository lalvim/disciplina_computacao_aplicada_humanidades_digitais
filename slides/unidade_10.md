---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 10"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 10

## Extração estruturada de textos

**Problema orientador:** como transformar passagens textuais em registros analisáveis sem apagar ambiguidade, contexto e proveniência?

[Capítulo no livro](../livro/capitulos/10-extracao/capitulo.qmd) · [Guia e notebooks](../unidade_10/README.md)

---

# Agenda

1. Localizar e tipificar menções
2. Normalizar, desambiguar e vincular entidades
3. Representar relações e eventos
4. Avaliar extrações e examinar erros
5. Observar a propagação de erros até um grafo
6. Integrar uma base derivada ao projeto

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- distinguir menção, entidade, alegação e registro;
- comparar regras, dicionários e modelos de NER;
- justificar uma vinculação ou a decisão “não resolvido”;
- modelar relações e eventos com evidência textual;
- interpretar precisão, revocação e F1;
- rastrear erros de uma extração até o grafo derivado;
- decidir se o método é adequado ao próprio corpus.

---

# O percurso da unidade

![w:1080 centralizada O percurso liga texto, reconhecimento de menções, vinculação, relações, eventos, avaliação e retorno às fontes.](../unidade_10/imagens/00_percurso_extracao.svg)

Cada transformação deve conservar um caminho de volta ao documento.

---

<!-- _class: exemplo -->

# Corpus fictício de extração

- **Corpus:** 12 documentos simulados, de 1901 a 1912, em três jornais.
- **Catálogo de autoridade:** 12 pessoas, organizações e lugares com variantes.
- **Referência anotada:** 12 menções em quatro documentos para avaliação.
- **Finalidade:** praticar NER, vinculação, eventos e grafos derivados.

“Santa Rita” e todas as demais pessoas, instituições e ocorrências são didáticas.
Nenhuma linha sustenta afirmações históricas reais.

---

<!-- _class: exemplo -->

# Antes da teoria: quem é “Santa Rita”?

> “O vapor **Santa Rita** chegou a Porto Claro; não se trata da cidade
> homônima.” — D008, exemplo fictício

O catálogo contém uma cidade chamada Santa Rita, com identificador `L002`.

Uma busca por igualdade de texto propõe `Santa Rita → L002`.

<p class="pergunta">A correspondência entre nomes basta para identificar uma entidade?</p>

---

# A frase já contém a contestação

![w:1040 centralizada A menção Santa Rita conduz a dois candidatos; o contexto de D008 sustenta embarcação e rejeita a cidade L002.](imagens/unidade_10/01_ambiguidade_santa_rita.svg)

A decisão responsável é **não vincular a L002** e preservar a evidência que
permitiu rejeitar esse candidato.

---

<!-- _class: atividade -->

# U10-A01 · Menção, entidade ou alegação?

**Modalidade:** duplas · **Em aula:** 8 min
**Produto:** classificação acompanhada de evidência e incerteza

Classifiquem:

1. `Ana F.`;
2. `P001`;
3. “Ana fundou a Liga”.

Expliquem o que cada registro afirma e o que ainda precisa ser verificado.

[Guia e notebooks da unidade](../unidade_10/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U10-A01

| Exemplo | Classificação | O que conferir |
|---|---|---|
| “Ana F.” em D007 | Menção | Localize a forma escrita no trecho. |
| P001 | Identificador da entidade no catálogo | Confirme com variantes e contexto que a menção se refere a Ana Ferreira. |
| “Ana fundou a Liga” | Alegação sobre um evento | D001 sustenta a extração. Para uma afirmação histórica, examine a fonte. |

---

<!-- _class: divisor -->

# 1 · O que o sistema localiza?

## Reconhecimento de entidades nomeadas

---

# NER marca sequências e atribui tipos

**Reconhecimento de entidades nomeadas (NER)** procura menções como:

- pessoas;
- organizações;
- lugares;
- datas;
- outros tipos definidos pelo projeto.

Ele localiza uma cadeia candidata; não resolve sozinho quem ou o que ela designa.

*(Jurafsky e Martin, 2026; Ehrmann et al., 2023)*

---

# Três famílias de método, três compromissos

![w:1040 centralizada Regras, dicionários e modelos aprendidos têm diferentes graus de transparência, cobertura e necessidade de dados.](../unidade_10/imagens/01_metodos_ner.svg)

Pergunta adequada não é “qual método é melhor?”, mas “qual combinação serve ao
corpus, ao tipo de entidade e ao custo do erro?”.

---

# Um dicionário reconhece o que conhece

| Forma encontrada | ID | Tipo | Nome canônico |
|---|---|---|---|
| Ana F. | P001 | pessoa | Ana Ferreira |
| Associação Aurora | O001 | organização | Liga Aurora |
| Porto Claro | L001 | lugar | Porto Claro |

**Vantagem:** regra transparente no domínio conhecido.  
**Limite:** variantes ausentes permanecem invisíveis.

---

# Posições tornam a extração verificável

```text
D001: Em 12 de março de 1901, Ana Ferreira fundou…
                              ^-----------^
                              início=24, fim=36
```

Guardar documento, início e fim permite:

- realçar a menção no texto;
- conferir a fronteira;
- comparar anotações;
- retornar à fonte após a análise.

---

# Cobertura aparente pode esconder erro

![w:1040 centralizada Barras mostram onze menções de pessoas, dezesseis de organizações e oito de lugares encontradas pelo dicionário.](imagens/unidade_10/02_extracoes_por_tipo.svg)

Uma das oito correspondências de lugar é “Santa Rita” em D008: quantidade maior
não implica qualidade maior.

---

<!-- _class: exemplo -->

# Uma data tem partes que se repetem

Antes de ler a expressão regular, separe as partes da data que a regra vai procurar.

![centralizada w:1100 A frase é examinada em busca de cinco partes em sequência: dia, de, nome do mês, de e ano com quatro dígitos. O trecho 12 de março de 1901 atende ao padrão.](imagens/unidade_10/06_regex_data_passos.svg)

---

# Regex reconhece forma, não significado

```python
padrao_data = r"\b\d{1,2} de [a-zç]+ de \d{4}\b"
```

A regra encontra “12 de março de 1901” porque a cadeia segue um padrão.

Ela não sabe:

- se a data é do acontecimento ou da publicação;
- qual calendário está em uso;
- se houve erro de OCR;
- se a passagem nega ou cita a ocorrência.

---

# Fontes históricas desafiam o reconhecimento

- grafias e abreviações variam no tempo;
- OCR introduz caracteres e fronteiras incorretas;
- categorias atuais podem não corresponder às fontes;
- nomes mudam, coexistem ou permanecem incompletos;
- modelos treinados em outro domínio podem perder desempenho.

Por isso, uma amostra anotada no próprio corpus é indispensável.

*(Ehrmann et al., 2023)*

---

<!-- _class: divisor -->

# 2 · De uma forma a um referente

## Normalização, desambiguação e vinculação

---

<!-- _class: exemplo -->

# O nome coincide. A frase decide o vínculo

O catálogo sugere L002 para o nome Santa Rita. Compare onde esse nome aparece em duas frases.

![centralizada w:1100 O nome Santa Rita gera o mesmo candidato L002 em duas frases. Em D005 a expressão indica lugar; em D008 a palavra vapor indica uma embarcação e o candidato é rejeitado.](imagens/unidade_10/07_vinculo_em_contexto.svg)

---

# Três operações cumprem papéis diferentes

| Operação | Pergunta | Exemplo |
|---|---|---|
| normalizar | como comparar grafias? | `Dra. Ana Ferreira` → forma comparável |
| vincular | qual ID representar? | `Ana F.` → `P001` |
| desambiguar | qual candidato cabe no contexto? | cidade ou embarcação? |

Normalização aproxima cadeias; não prova identidade.

---

# Um catálogo de autoridade preserva variantes

| ID | Nome canônico | Tipo | Variantes |
|---|---|---|---|
| P001 | Ana Ferreira | pessoa | Ana F.; Dra. Ana Ferreira |
| O001 | Liga Aurora | organização | Associação Aurora |
| L002 | Santa Rita | lugar | cidade de Santa Rita |

O identificador reúne formas, enquanto o catálogo registra por que elas foram
consideradas equivalentes.

---

# Vinculação é uma decisão contextual

![w:1030 centralizada Variantes podem convergir para um identificador, mas uma forma homônima deve permanecer não resolvida quando o contexto contradiz o candidato.](../unidade_10/imagens/02_vinculacao.svg)

O sistema precisa admitir três resultados: **vinculado**, **não vinculado** e
**não resolvido**.

---

# Compare duas ocorrências de “Santa Rita”

| Documento | Contexto | Decisão |
|---|---|---|
| D004 | “Hospital Central **de Santa Rita**” | candidato L002 plausível |
| D008 | “**vapor Santa Rita**… não se trata da cidade” | rejeitar L002 |

A mesma cadeia recebe decisões diferentes porque o contexto participa da evidência.

---

# “Não resolvido” é um resultado informativo

Use-o quando:

- faltam elementos para escolher entre homônimos;
- o catálogo não contém o referente;
- a fonte está danificada;
- os anotadores discordam após revisar o contexto.

Forçar um ID melhora artificialmente a completude e pode fabricar conexões.

---

<!-- _class: atividade -->

# U10-A03 · Ficha de vinculação

**Modalidade:** decisão individual e adjudicação em trio · **Em aula:** 12 min
**Produto:** quatro fichas com evidência, decisão e confiança

Incluam D008 e registrem explicitamente: `não vincular a L002`.

Na adjudicação, comparem a justificativa — não apenas o ID final.

Use o notebook [Notebook da atividade](../unidade_10/02_desambiguacao_e_vinculacao.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U10-A03 · Fichas de vinculação

| Documento | Menção | Evidência para a decisão | Decisão | Confiança |
|---|---|---|---|---|
| D001 | Ana Ferreira | Nome completo cadastrado | Vincular a P001 | Alta |
| D007 | Ana F. | Variante cadastrada e contexto da Liga Aurora | Vincular a P001 | Média |
| D002 | Escola Livre | A frase menciona a inauguração da instituição | Vincular a O002 | Alta |
| D008 | Santa Rita | “O vapor Santa Rita” indica uma embarcação | Não vincular a L002 | Alta |

Em D008, a confiança alta diz respeito à rejeição do vínculo com a cidade. A identidade da embarcação continua em aberto.

---

<!-- _class: divisor -->

# 3 · Do trecho a uma alegação estruturada

## Relações, eventos e tabelas

---

# Relação e evento respondem a perguntas distintas

| Estrutura | Ênfase | Exemplo didático |
|---|---|---|
| relação | vínculo relativamente estável | organização localizada em lugar |
| evento | ocorrência situada | pessoa ingressou em organização em 1909 |

A fronteira depende do modelo de pesquisa. Ambos são alegações apoiadas por fontes.

---

# Uma frase distribui papéis

![w:1030 centralizada O trecho de D002 sustenta um registro de inauguração com campos para tipo, agente, instituição inaugurada e data.](../unidade_10/imagens/03_evento.svg)

O esquema explicita o que o texto permite representar e quais detalhes ficam de fora.

---

# Esquema mínimo de evento

| Campo | Valor extraído de D001 |
|---|---|
| tipo | fundação |
| participante 1 | Ana Ferreira |
| participante 2 | Liga Aurora |
| tempo | 1901 |
| evidência | “Ana Ferreira fundou a Liga Aurora” |
| método | regra |

Documento e evidência não são metadados opcionais: sustentam a linha.

---

# O corpus produz uma cronologia de alegações

![w:1040 centralizada Linha do tempo mostra quatro alegações extraídas por regras e vinculadas aos documentos D001, D002, D009 e D012.](imagens/unidade_10/03_linha_do_tempo_eventos.svg)

A visualização organiza o que as regras registraram; não comprova que os eventos
ocorreram como narrados.

---

# Negação, hipótese e citação mudam o registro

Compare:

- “Ana fundou a Liga.” — afirmação;
- “Ana **não** fundou a Liga.” — negação;
- “Ana **teria fundado** a Liga.” — modalidade;
- “Bento **afirmou que** Ana fundou a Liga.” — atribuição.

Uma regra que procura apenas `Ana + fundou + Liga` colapsa quatro situações.

---

<!-- _class: atividade -->

# U10-A04 · Do trecho ao registro

**Modalidade:** trios — modelador, crítico e documentador · **Em aula:** 12 min
**Produto:** tabela de eventos/relações e uma perda documentada

Modelem D003, D009 e D010. Para cada passagem, registrem papéis, tempo,
evidência e incerteza; depois comparem com a regra automática.

Use o notebook [Notebook da atividade](../unidade_10/03_relacoes_eventos_e_tabelas.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U10-A04

| Fonte | Ocorrência | Papéis | Tempo e limite |
|---|---|---|---|
| D003 | “escreveu a” | Bento Reis escreve a Ana Ferreira sobre a Escola Livre. | 4/5/1903. A escola é o assunto. |
| D009 | “deixou” | Dora Silva sai da Biblioteca Popular. | 1909 é o ano do documento. |
| D009 | “ingressou” | Dora Silva entra na Liga Aurora. | 1909 é o ano do documento. |
| D010 | “realizou campanha com” | Liga Aurora e Hospital Central atuam em Porto Claro. | 1910 é o ano do documento. Os papéis específicos ficam em aberto. |

A regra que procura “ingressou” em D009 deixa a saída de fora.

---

<!-- _class: divisor -->

# 4 · Como medir sem abandonar os casos?

## Avaliação e validação humana

---

# “Ouro” é referência, não verdade infalível

Uma amostra anotada permite comparar decisões sob um protocolo explícito.

Ela também pode conter:

- desacordo entre anotadores;
- categorias ambíguas;
- fronteiras inconsistentes;
- lacunas do próprio esquema.

Documente quem anotou, com quais instruções e como divergências foram adjudicadas.

---

# O critério de correspondência deve ser declarado

Uma previsão pode coincidir com a referência em diferentes níveis:

1. mesmo documento;
2. mesmos limites da menção;
3. mesmo tipo;
4. mesma identidade.

Nesta unidade, a avaliação exige os quatro. Um acerto parcial continua sendo um
caso importante para diagnóstico.

---

# A amostra contém três resultados

![w:1040 centralizada O diagrama mostra onze verdadeiros positivos, um falso positivo e um falso negativo na comparação com a anotação de referência.](imagens/unidade_10/04_avaliacao_extracoes.svg)

O falso positivo e o falso negativo vêm da mesma cadeia, mas de representações
incompatíveis para D008.

---

# Precisão pergunta: quanto do extraído está correto?

![bg right:43% contain O diagrama apresenta onze verdadeiros positivos, um falso positivo e um falso negativo.](imagens/unidade_10/04_avaliacao_extracoes.svg)

$$
\text{Precisão}=\frac{VP}{VP+FP}
$$

**Em linguagem comum:** entre as linhas propostas pelo sistema, qual parcela
coincide com a referência?

**Exemplo:** $11/(11+1)=0{,}917$, ou **91,7%**.

---

# Revocação pergunta: quanto do esperado foi encontrado?

![bg right:43% contain O diagrama apresenta onze verdadeiros positivos, um falso positivo e um falso negativo.](imagens/unidade_10/04_avaliacao_extracoes.svg)

$$
\text{Revocação}=\frac{VP}{VP+FN}
$$

**Em linguagem comum:** entre as menções da referência, qual parcela o sistema
recuperou corretamente?

**Exemplo:** $11/(11+1)=0{,}917$, ou **91,7%**.

---

# F1 equilibra precisão e revocação

![bg right:43% contain O diagrama permite observar os componentes usados no cálculo de precisão, revocação e F1.](imagens/unidade_10/04_avaliacao_extracoes.svg)

$$
F_1=2\frac{\text{Precisão}\times\text{Revocação}}
{\text{Precisão}+\text{Revocação}}
$$

**Exemplo:** $2(0{,}917\times0{,}917)/(0{,}917+0{,}917)=0{,}917$.

Leitura: nesta amostra, as duas dimensões têm o mesmo desempenho.

---

<!-- _class: exemplo -->

# Reconhecimento por dicionário e por spaCy

Na **busca por dicionário**, a regra procura nomes e variantes em uma tabela de consulta. Ao encontrar *Ana F.*, por exemplo, atribui o tipo **pessoa** registrado na tabela.

Nos mesmos 12 excertos fictícios, avaliamos se cada método acertou o **trecho e o tipo** da menção.

| Método avaliado | F1 |
|---|---:|
| **Busca por dicionário** | **0,986** |
| Modelo treinado do spaCy | 0,708 |

**D004:** o spaCy marcou todo *Hospital Central de Santa Rita* como lugar. **D008:** ambos marcaram o nome do vapor *Santa Rita* como lugar.

**Decida:** como testaria uma correção para cada erro?

[Dicionário de nomes usado na busca (CSV)](../livro/capitulos/10-extracao/dados/autoridades.csv) · [Experimento completo](../livro/capitulos/10-extracao/capitulo.qmd#ner-modelo-treinado)

---

<!-- _class: gabarito -->

# Gabarito · Leitura do caso

| Caso | Erro encontrado | Teste para avaliar a correção |
|---|---|---|
| D004 | O spaCy marcou todo “Hospital Central de Santa Rita” como lugar. | Confira os limites de organização e lugar em nomes institucionais com topônimos. |
| D008 | Os dois métodos marcaram o nome do vapor Santa Rita como lugar. | Compare trechos com embarcações e cidades homônimas e teste pistas de tipo, como “vapor”. |

---

# Um grafo derivado precisa conservar proveniência

| Origem | Relação | Destino | Documento |
|---|---|---|---|
| Ana Ferreira | fundou | Liga Aurora | D001 |
| Liga Aurora | inaugurou | Escola Livre | D002 |
| Dora Silva | ingressou em | Liga Aurora | D009 |
| Escola Livre | contratou | Eva Lima | D012 |

Sem o documento e o trecho, a aresta fica difícil de contestar ou corrigir.

---

<!-- _class: atividade -->

# U10-A05 · Erro em cascata

**Modalidade:** duplas · **Em aula:** 12 min
**Produto:** duas linhas de auditoria e comparação antes/depois

1. Expliquem um falso positivo e um falso negativo.
2. Mostrem como cada erro alteraria o grafo.
3. Proponham uma correção.
4. Reavaliem exatamente a mesma amostra.

Use o notebook [Notebook da atividade](../unidade_10/04_avaliacao_validacao_e_rede.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U10-A05

| Erro | Como afeta o grafo | Correção a testar |
|---|---|---|
| Falso positivo em D008 | Liga o nó da cidade ao evento de chegada do vapor. | Use o contexto “vapor” para distinguir embarcação e lugar. |
| Falso negativo em D009 | Omite a saída de Dora Silva da Biblioteca Popular. | Acrescente uma regra para saída e confira os papéis. |

Reavalie D008 e D009 no mesmo conjunto de referência e compare as arestas antes e depois.

---

<!-- _class: divisor -->

# 5 · Oficina

## Base estruturada derivada de textos

---

# Produto: uma seção no mesmo relatório-notebook

![w:1060 centralizada A entrega encadeia definição do esquema, amostra anotada, extração, avaliação, inspeção de erros e interpretação.](../unidade_10/imagens/05_entrega.svg)

Não é um arquivo isolado: a seção deve continuar o problema, o corpus e as
decisões documentadas nas unidades anteriores.

---

<!-- _class: atividade -->

# U10-A06 · Incremento do relatório-notebook

**Modalidade:** projeto individual ou grupo do projeto · **Em aula:** 45 min
**Produto:** seção cumulativa com esquema, extração e validação

Trabalhe no próprio corpus. Preserve texto original, identificadores, método,
incerteza e decisões de exclusão.

Se não adotar o método, apresente diagnóstico e alternativa.

[Guia e notebooks da unidade](../unidade_10/README.md)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U10-A06

**Exemplo de entrega.**

**Entrega-modelo:** extraia eventos de ingresso das atas. Guarde documento, trecho, posição, organização, participante, método e confiança.

**Validação:** anote uma amostra à mão. Compare falsos positivos e negativos, registre revisões e recupere a evidência de duas linhas extraídas.

Se os papéis estiverem implícitos demais para uma regra, faça codificação manual de uma amostra e justifique o recorte.

---

# Checklist antes de concluir

- [ ] menção e entidade estão separadas;
- [ ] cada linha retorna ao documento e ao trecho;
- [ ] homônimos admitem “não resolvido”;
- [ ] negação, modalidade e citação foram consideradas;
- [ ] avaliação informa critério, contagens e amostra;
- [ ] erros foram lidos em contexto;
- [ ] gráficos ou grafos não excedem a evidência textual.

---

# Retorno ao exemplo inicial

![w:1010 centralizada A menção Santa Rita conduz a cidade ou embarcação; o contexto sustenta a rejeição do identificador de lugar.](imagens/unidade_10/01_ambiguidade_santa_rita.svg)

O caso D008 ensina o percurso inteiro: reconhecer a menção, propor candidato,
ler o contexto, rejeitar a ligação inadequada e impedir um erro no grafo.

---

<!-- _class: atividade -->

# Saída · Uma linha, uma fonte, uma ressalva

**Modalidade:** individual · **Tempo:** 5 minutos  
**Produto:** três frases para o relatório-notebook

Escolha uma linha extraída e registre:

1. qual trecho a sustenta;
2. qual decisão transformou texto em campos;
3. qual incerteza deve acompanhar seu uso analítico.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“D002 sustenta um evento de inauguração com Liga Aurora como agente. A regra extrai a construção ‘Liga Aurora inaugurou a Escola Livre’ e preserva o trecho. A data do evento fica em aberto, embora o documento seja de 1902.”

---

# Referências — 1/2

- EHRMANN, M.; HAMDI, A.; LINHARES PONTES, E.; ROMANELLO, M.; DOUCET, A.
  Named Entity Recognition and Classification in Historical Documents: A
  Survey. *ACM Computing Surveys*, 56(2), art. 27, 2023.
  <https://doi.org/10.1145/3604931>
- JURAFSKY, D.; MARTIN, J. H. *Speech and Language Processing*. 3. ed.,
  manuscrito on-line, 2026. Capítulos 18, 21 e 24.
  <https://web.stanford.edu/~jurafsky/slp3/>

---

# Referências — 2/2

- VAN HOOLAND, S.; VERBORGH, R. *Linked Data for Libraries, Archives and
  Museums: How to Clean, Link and Publish Your Metadata*. Facet, 2014.
- HOGAN, A. et al. Knowledge Graphs. *ACM Computing Surveys*, 54(4), art. 71,
  2021. <https://doi.org/10.1145/3447772>
- Dados, documentos, personagens e instituições desta apresentação são
  **inteiramente fictícios** e foram criados para ensino. Não sustentam
  afirmações históricas reais.
