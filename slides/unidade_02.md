---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 2"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 2

## Construção e documentação da base

**Problema orientador:** quais dados são necessários e como saber se eles representam adequadamente o fenômeno investigado?

[Capítulo no livro](../livro/capitulos/02-fontes/capitulo.qmd) · [Guia e notebooks](../unidade_02/README.md)

---

# Agenda

1. Delimitar população, fontes e corpus
2. Tornar a seleção explícita e reproduzível
3. Examinar cobertura, vieses e silêncios
4. Documentar campos, identificadores e proveniência
5. Relacionar FAIR, CARE e *datasheets*
6. Construir o protocolo da base do projeto

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- distinguir população de interesse, população acessível e corpus;
- classificar fontes em relação à pergunta;
- justificar inclusão, exclusão e casos limítrofes;
- avaliar cobertura sem prometer representatividade automática;
- documentar metadados, identificadores e proveniência;
- discutir acesso, autoridade, benefício e responsabilidade;
- produzir um protocolo de base auditável e viável.

---

# Um percurso cumulativo

![w:1110 centralizada Percurso dos Notebooks 00 a 05: diagnóstico, seleção, cobertura, documentação, governança e oficina conduzem a um protocolo defensável.](../unidade_02/imagens/00_percurso_unidade.svg)

Uma lacuna percebida adiante pode exigir retorno às fontes ou aos critérios de
seleção.

---

<!-- _class: exemplo -->

# Catálogo fictício usado na unidade

- **Unidade de observação:** 16 fontes catalogadas entre 1890 e 1904.
- **Cobertura:** quatro instituições, seis tipos documentais, Capital e Interior.
- **Campos principais:** localização, digitalização, acesso e qualidade dos metadados.
- **Arquivos de apoio:** dicionário de dados e registro de proveniência.

A distribuição foi construída para discutir seleção, ausências e cobertura. Não
representa acervos ou instituições reais.

---

<!-- _class: exemplo -->

# Catálogo e dicionário: duas unidades distintas

<div class="duas-colunas">

<div>

### [`catalogo_fontes.csv`](../unidade_02/dados/catalogo_fontes.csv)

| id | instituição | tipo | ano | acesso |
|---|---|---|---:|---|
| A001 | Arquivo Municipal | ata | 1890 | público |
| A002 | Arquivo Municipal | ata | 1891 | público |
| A003 | Arquivo Municipal | requerimento | 1892 | restrito |

Cada linha representa uma fonte catalogada; cinco de dez campos são mostrados.

</div>

<div>

### [`dicionario_dados.csv`](../unidade_02/dados/dicionario_dados.csv)

| campo | tipo | regra |
|---|---|---|
| id_fonte | texto | único e não vazio |
| instituicao | categoria | quatro valores previstos |
| tipo_documental | categoria | vocabulário controlado |

Cada linha descreve um campo do catálogo.

</div>

</div>

---

<!-- _class: exemplo -->

# A proveniência também possui registros

### [`proveniencia_catalogo.json`](../unidade_02/dados/proveniencia_catalogo.json)

| Campo lógico | Valor de exemplo |
|---|---|
| título | Catálogo didático de fontes |
| natureza | dados inteiramente fictícios |
| responsável | equipe docente |
| finalidade | demonstrar seleção, cobertura, metadados e proveniência |
| transformação[0] | atribuição manual de identificadores |

O JSON não é uma planilha: a tabela apresenta uma visão lógica de alguns campos e
de um item da lista de transformações.

---

<!-- _class: exemplo -->

# Antes da teoria: duas bases plausíveis

<div class="duas-colunas">

<div class="cartao">

### Base A

10.000 jornais digitalizados, concentrados em duas capitais e disponíveis para
download.

</div>

<div class="cartao">

### Base B

800 jornais de seis localidades, consultados em formatos e condições de acesso
diferentes.

</div>

</div>

<br>

> Qual base é “melhor” para estudar a circulação regional de ideias?

---

# O tamanho não decide sozinho

<div class="duas-colunas">

<div>

![w:560 centralizada Fontes heterogêneas atravessam filtros de seleção até formar uma base, enquanto exclusões permanecem documentadas.](../unidade_02/imagens/00_abertura_conceitual.png)

<p class="fonte">Ilustração conceitual; não representa um acervo histórico real.</p>

</div>

<div>

Antes de escolher, precisamos saber:

- qual é a pergunta e a unidade de análise;
- quais lugares, períodos e grupos estão cobertos;
- como a seleção e as transformações foram feitas;
- quem pode autorizar acesso e reutilização.

</div>

</div>

<p class="pergunta">Uma base é adequada em relação a uma pergunta e a condições de uso.</p>

---

<!-- _class: atividade -->

# U02-A01 · Diagnóstico inicial

**Modalidade:** individual · **Em aula:** 8 min
**Produto:** quatro respostas breves e uma dúvida

1. Coleção digitalizada é necessariamente representativa?
2. Não localizar uma fonte equivale a encontrar uma célula vazia?
3. O que você precisaria saber para reutilizar uma base?
4. Dados públicos dispensam avaliação ética ou legal?

> Guarde as respostas: elas serão revisitadas ao final da unidade.

[Atividade completa no notebook](../unidade_02/00_guia_da_unidade.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U02-A01

A coleção digitalizada reflete escolhas de preservação, acesso e digitalização. A representatividade depende de como os registros chegaram à base.

Uma fonte não localizada e um campo vazio são lacunas em pontos diferentes. Registre cada uma com seu motivo.

Para reutilizar, confira as regras de coleta, campos, versões e licença. Mesmo em acesso público, examine direitos, riscos e finalidade.

---

<!-- _class: divisor -->

# 1 · De onde vêm os registros?

## A base começa antes da planilha

---

<!-- _class: exemplo -->

# O catálogo tem 16 registros. O corpus terá 9.

Os critérios do exemplo exigem:

- ano entre 1890 e 1900;
- item localizado;
- representação digital disponível;
- acesso público ou mediante autorização.

Sete registros ficam de fora. Isso é apenas uma operação técnica?

<!--
Peça previsões: quais instituições, grupos ou tipos documentais podem perder
presença? Só depois mostre o diagrama dos conjuntos.
-->

---

# População, acesso e corpus

| Conjunto | Pergunta |
|---|---|
| população de interesse | sobre quais casos queremos argumentar? |
| população acessível | quais casos conseguimos localizar e consultar? |
| corpus | quais casos foram efetivamente selecionados? |

Entre eles existem mediações: produção, preservação, catalogação,
digitalização, localização, acesso e escolhas da pesquisa.

---

# Fonte primária, secundária e dado derivado

| Papel na pesquisa | Definição operacional |
|---|---|
| fonte primária | vestígio mobilizado como evidência sobre o contexto investigado |
| fonte secundária | interpretação posterior baseada em fontes e outras interpretações |
| dado derivado | representação produzida por transcrição, OCR, anotação ou transformação |

Uma planilha derivada não substitui o documento: precisa permanecer ligada à
fonte e às decisões que a produziram.

<p class="fonte">American Historical Association (2023).</p>

---

# Antes de filtrar, escreva a regra

| Elemento | Exemplo |
|---|---|
| campo | `ano` |
| regra | entre 1890 e 1900, inclusive |
| justificativa | corresponde ao recorte da pergunta |
| evidência | valor registrado no catálogo |
| caso limítrofe | data aproximada ou intervalo |
| tratamento | manter separado até verificação |

Uma regra reproduzível pode continuar substantivamente inadequada. Por isso,
ela precisa de justificativa.

---

<!-- _class: exemplo -->

# Quais fichas passam pelos quatro critérios?

Leia duas fichas do catálogo. A regra exige que as quatro condições estejam satisfeitas.

![centralizada w:1100 A001 atende ao período, localização, digitalização e acesso. A003 fica fora porque não foi digitalizada e tem acesso restrito.](imagens/unidade_02/06_selecao_fichas.svg)

---

# A lógica da seleção

```python
corpus = catalogo[
    periodo & localizado & digitalizado & acesso
]
```

O código aplica quatro condições. Ele não decide:

- se o recorte responde à pergunta;
- se “digitalizado” deve ser obrigatório;
- se uma consulta presencial seria viável;
- se a condição de acesso permite reutilização.

---

# Excluir também produz dados

| ID | fora do período | não localizado | sem digitalização | acesso incompatível |
|---|:---:|:---:|:---:|:---:|
| A003 | não | não | sim | sim |
| A005 | sim | não | não | não |
| D001 | não | sim | sim | sim |

Um registro pode ter mais de um motivo. Guardar apenas o corpus final apaga o
processo que o produziu.

---

<!-- _class: divisor -->

# 2 · Quem e o que permanece visível?

## Cobertura, vieses e silêncios

---

<!-- _class: atividade -->

# U02-A04 · Leia a comparação antes da definição

![centralizada w:770 Barras comparam o catálogo e o corpus por grupo após a aplicação dos critérios de seleção](../unidade_02/imagens/02_cobertura_catalogo_corpus.svg)

**Em aula:** 8 min. Identifique um grupo ausente, um que diminuiu e um que permaneceu. Proponha uma regra de seleção que poderia explicar cada mudança.

[Notebooks da unidade](../unidade_02/02_cobertura_vieses_e_silencios.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U02-A04

| Grupo | Catálogo | Corpus | Hipótese a conferir na ficha |
|---|---:|---:|---|
| Família proprietária | 2 | 0 | As duas fichas podem estar fora do período ou indisponíveis. |
| Trabalhadores | 2 | 1 | A regra de digitalização ou acesso pode explicar a exclusão. |
| Público leitor | 5 | 4 | O grupo segue majoritário. Confira o motivo da ficha excluída. |

A lista de exclusões permite testar as hipóteses caso a caso.

---

# Cobertura não é representatividade

- **Cobertura:** quais períodos, lugares, instituições, tipos ou grupos aparecem
  na base.
- **Representatividade:** em que condições o conjunto sustenta inferências sobre
  uma população.

Um corpus pode cobrir muitos anos e excluir sistematicamente certas
experiências. Também pode ser valioso sem representar estatisticamente uma
população, desde que seu alcance seja explicitado.

---

# Uma razão de cobertura local

![bg right:40% contain O catálogo contém duas ocorrências do grupo trabalhadores e o corpus retém uma delas.](../unidade_02/imagens/02_cobertura_catalogo_corpus.svg)

Para um grupo $g$, podemos comparar catálogo e corpus:

$$
C_g=\frac{n_{g,\,\mathrm{corpus}}}{n_{g,\,\mathrm{catalogo}}}
$$

Exemplo para “trabalhadores”:

$$
C_{\mathrm{trab}}=\frac{1}{2}=0{,}5=50\%
$$

Isto mede retenção **neste catálogo fictício**. Não mede importância social nem
representatividade da população histórica.

---

# Três ausências que exigem respostas diferentes

![w:1120 centralizada Cadeia da experiência ao registro, à preservação, à base e ao campo preenchido, com diferentes pontos de ausência.](../unidade_02/imagens/02_cadeia_ausencias.svg)

Preencher uma célula não recupera uma experiência que nunca foi registrada.

---

# Silêncios são produzidos

Pergunte quem pôde:

- participar do acontecimento registrado;
- produzir o relato;
- preservar o documento;
- classificá-lo e descrevê-lo;
- autorizar seu acesso;
- narrá-lo como história.

Arquivos e bases não apenas guardam memória: também participam de sua produção.

<p class="fonte">Trouillot (1995); Schwartz e Cook (2002).</p>

---

# Quando a seleção produz viés?

Há **viés de seleção** quando a probabilidade de inclusão se relaciona
sistematicamente a características relevantes para a pergunta.

Exemplo: exigir digitalização pode favorecer:

- instituições com mais recursos;
- materiais em melhor estado;
- gêneros mais fáceis de digitalizar;
- coleções com acesso menos restrito.

Uma associação observada é sinal para investigar o mecanismo — não sua prova
histórica definitiva.

---

<!-- _class: exemplo -->

# Educação · Onde as escolas saem da base?

Um cadastro fictício tem **40 escolas urbanas e 20 rurais**. Sorteamos 12 de cada estrato.

| Localização | Convidadas | Responderam | Preencheram o item |
|---|---:|---:|---:|
| Urbana | 12 | 10 | 8 |
| Rural | 12 | 9 | 7 |

**Em dupla:** quais perdas estão no cadastro, na resposta ao questionário ou no item? O mesmo peso para cada escola sorteada reproduz a composição do cadastro?

[Caso completo](../livro/capitulos/15-aplicacoes/capitulo.qmd#educacao-sorteio) · [Cadastro](../livro/capitulos/15-aplicacoes/dados/cadastro-amostragem.csv) · [Respostas](../livro/capitulos/15-aplicacoes/dados/respostas-amostragem.csv)

---

<!-- _class: gabarito -->

# Gabarito · Leitura do caso

| Localização | Cadastro | Sorteadas | Responderam | Preencheram o item |
|---|---:|---:|---:|---:|
| Urbana | 40 | 12 | 10 | 8 |
| Rural | 20 | 12 | 9 | 7 |

**Sorteio:** as frações são 12/40 e 12/20. Dar o mesmo peso a cada escola sorteada deixa os dois grupos com a mesma representação, embora o cadastro tenha o dobro de escolas urbanas.

**Perdas:** duas urbanas e três rurais ficaram sem responder ao questionário. Mais duas de cada grupo deixaram o item vazio. Para verificar quem ficou fora do cadastro, procure outra lista de referência.

---

<!-- _class: atividade -->

# U02-A05 · Matriz de cobertura

**Modalidade:** individual + discussão · **Em aula:** 12 min

**Produto:** matriz incorporada ao protocolo

| Dimensão | Desejada | Acessível | Lacuna | Consequência | Mitigação |
|---|---|---|---|---|---|
| temporal | … | … | … | … | … |
| geográfica | … | … | … | … | … |
| social | … | … | … | … | … |
| documental | … | … | … | … | … |

Inclua silêncios que uma coleta maior talvez não resolva.

[Atividade completa no notebook](../unidade_02/02_cobertura_vieses_e_silencios.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U02-A05

**Matriz-modelo:** documentos públicos de 1890 a 1900.

| Dimensão | Desejada | Acessível | Lacuna e ação |
|---|---|---|---|
| Temporal | Todos os anos de 1890 a 1900 | Fichas de seis anos | Indique os anos vazios e procure fontes complementares. |
| Geográfica | Capital e Interior | 5 fichas da Capital e 2 do Interior | Declare a cobertura desigual e busque fontes do Interior. |
| Social | Participação de trabalhadores | A004; A003 tem acesso restrito | Registre a perda e consulte o custodiante. |
| Documental | Comparação entre atas e cartas | Atas públicas; cartas pendentes | Adie o contraste até obter autorização para as cartas. |

Mais digitalização ajuda a recuperar material existente. Relatos nunca registrados exigem outras fontes.

---

<!-- _class: divisor -->

# 3 · Como tornar a base auditável?

## Metadados, identificadores e proveniência

---

<!-- _class: exemplo -->

# Uma linha sem documentação

| id | tipo | ano | grupo | acesso |
|---|---|---:|---|---|
| B002 | carta | 1893 | mulheres associadas | autorização |

Ainda precisamos saber:

- quem atribuiu `grupo` e segundo qual regra;
- o que “autorização” permite;
- qual instituição custodia a fonte;
- quando o registro foi obtido;
- que transformação o produziu.

---

# Quatro funções dos metadados

| Tipo | Exemplos | Para quê? |
|---|---|---|
| descritivo | título, autoria, data, assunto | compreender e localizar |
| administrativo | direitos, acesso, formato | gerir e usar |
| estrutural | página, parte, versão | relacionar componentes |
| proveniência | origem, agente, data, transformação | reconstruir trajetória |

As categorias podem se sobrepor. Elas funcionam aqui como roteiro de inspeção.

<p class="fonte">Riley (2017), retomado da Unidade 1; W3C PROV-O (2013).</p>

---

# O dicionário especifica o campo

| Elemento | Exemplo para `condicao_acesso` |
|---|---|
| definição | condição informada pelo custodiante |
| tipo | categoria |
| domínio/regra | público, restrito, mediante autorização… |
| origem | catálogo simulado |
| limitação | não equivale a licença de reutilização |

O dicionário registra o significado esperado; não garante que todos os valores
estejam corretos.

---

# Um bom identificador

Deve ser:

- **único** no escopo declarado;
- não vazio;
- estável o suficiente para manter relações;
- independente de atributos que podem mudar;
- documentado e, quando pertinente, persistente institucionalmente.

Título e número da linha são candidatos frágeis. Testar duplicatas verifica
unicidade atual, não persistência futura.

---

# Proveniência reconstrói a trajetória

![w:1110 centralizada Cadeia conecta fonte, registro, identificador, transformação e dado derivado; dicionário e proveniência cumprem funções complementares.](../unidade_02/imagens/03_documentacao_proveniencia.svg)

Um endereço eletrônico sozinho não documenta versão, data de acesso, autoria e
transformações.

---

# Entidade, atividade e agente

<div class="tres-colunas">

<div class="cartao">

### Entidade

Fonte, arquivo, registro, versão ou base.

</div>

<div class="cartao">

### Atividade

Digitalização, transcrição, seleção ou normalização.

</div>

<div class="cartao">

### Agente

Pessoa, equipe, instituição ou sistema responsável.

</div>

</div>

<p class="fonte">W3C, PROV-O (2013). O modelo não substitui padrões arquivísticos específicos.</p>

---

<!-- _class: atividade -->

# U02-A06 · Documentação do projeto

**Modalidade:** individual · **Em aula:** 14 min
**Produto:** estratégia de documentação e proveniência

Defina identificadores, metadados mínimos, campos e domínios, origem,
custodiante, versão, data de acesso, transformações e ligação com a fonte.

**Teste:** uma pessoa externa conseguiria interpretar os campos e reconstruir a
trajetória de um registro?

[Atividade completa no notebook](../unidade_02/03_metadados_identificadores_e_proveniencia.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U02-A06

**Exemplo de documentação da ata A001**

| Elemento | Como documentar |
|---|---|
| Identificador | A001 liga a tabela à ficha de origem. |
| Dicionário de dados | `ano` é o ano atribuído, representado por inteiro ou ausente. `condicao_acesso` guarda a condição informada pelo custodiante. |
| Proveniência | Registre custódia, versão, data da consulta, entrada, regra de recorte e responsável. |
| Conferência | Peça a outra pessoa que reabra a ficha, interprete os campos e refaça a transformação. |

---

<!-- _class: divisor -->

# 4 · Reutilizável por quem?

## Condições técnicas não encerram a governança

---

<!-- _class: exemplo -->

# Dois casos que desafiam “quanto mais aberto, melhor”

<div class="duas-colunas">

<div class="cartao">

### Caso 1

Imagens e API abertas de coleção indígena, publicadas sem participação do povo
relacionado.

</div>

<div class="cartao">

### Caso 2

Registros restritos por decisão comunitária, com metadados e procedimento de
acesso documentados.

</div>

</div>

<p class="pergunta">Qual caso está melhor governado? Quem pode responder?</p>

---

# FAIR: condições de reuso

| Princípio | Sentido | Evidência possível |
|---|---|---|
| F — *Findable* | encontrável | identificador e metadados ricos |
| A — *Accessible* | acessível | protocolo e condições explícitas |
| I — *Interoperable* | interoperável | formatos e vocabulários documentados |
| R — *Reusable* | reutilizável | proveniência, termos e limitações |

FAIR orienta objetos digitais para pessoas e máquinas; não garante justiça,
autorização comunitária ou ausência de dano.

<p class="fonte">Wilkinson et al. (2016).</p>

---

# Acessível não significa aberto

Uma base pode exigir autenticação ou autorização e continuar acessível segundo
um protocolo claro.

Perguntas úteis:

- os metadados podem ser encontrados?
- as condições de acesso estão descritas?
- existe procedimento de solicitação?
- o protocolo pode ser aplicado?
- as restrições possuem justificativa e autoridade?

“Consigo baixar?” é uma pergunta insuficiente.

---

# CARE: pessoas e propósitos no centro

| Princípio | Pergunta situada |
|---|---|
| C — benefício coletivo | prioridades e benefícios são definidos pelos povos? |
| A — autoridade para controlar | quem decide coleta, acesso, uso e reuso? |
| R — responsabilidade | quais relações e deveres de cuidado permanecem? |
| E — ética | como minimizar danos e promover justiça? |

CARE nasce da soberania de dados indígenas e não deve ser convertido em uma
lista ética genérica.

<p class="fonte">Carroll et al. (2020).</p>

---

<!-- _class: alerta -->

# Aplicar CARE exige relação e autoridade reais

Quando houver dados, conhecimentos, territórios ou patrimônio de povos
indígenas:

- participação não é apenas consulta simbólica;
- preencher um formulário individualmente não demonstra conformidade;
- abertura técnica não supera autoridade comunitária;
- benefícios e riscos precisam ser definidos com os povos envolvidos.

Em outros contextos, CARE pode provocar perguntas úteis, mas o projeto não deve
alegar adesão sem justificar âmbito e governança.

---

# *Datasheets*: documentar o ciclo de vida

| Parte | O que registrar nas Humanidades Digitais |
|---|---|
| motivação | pergunta, equipe, instituição, financiamento |
| composição | unidade, corpus, campos, lacunas, grupos representados |
| coleta | fontes, custodiantes, seleção e autorizações |
| processamento | OCR, transcrição, classificação, exclusões, versões |
| usos | aplicações previstas, inadequadas, riscos e limites |
| distribuição | acesso, licença, termos e documentação |
| manutenção | responsável, correções, versões e descontinuação |

<p class="fonte">Gebru et al. (2021), adaptado criticamente para bases de Humanidades Digitais.</p>

---

# Dados pessoais: acesso público não encerra a análise

Antes de coletar ou republicar, examine:

- finalidade e necessidade;
- minimização dos dados;
- pessoas e grupos potencialmente afetados;
- segurança e controle de acesso;
- risco de reidentificação;
- direitos autorais, licença e termos de uso;
- necessidade de avaliação ética e orientação institucional.

<p class="fonte">LGPD, Lei nº 13.709/2018; guia orientativo da ANPD (2023, portal atualizado em 2025).</p>

---

<!-- _class: divisor -->

# 5 · Oficina: protocolo da base

## Transformar decisões dispersas em um desenho defensável

---

# As seções precisam sustentar umas às outras

![w:1110 centralizada Pergunta, fontes, seleção, cobertura, documentação, responsabilidade e viabilidade convergem para um protocolo defensável.](../unidade_02/imagens/05_protocolo_integrado.svg)

Se a pergunta mudar, revise unidade, fontes, critérios, cobertura e riscos.

---

<!-- _class: atividade -->

# U02-A10 · Produto da oficina

**Modalidade:** elaboração individual · **Em aula:** 40 min
**Produto:** protocolo da base do projeto cumulativo

O protocolo reúne:

- alinhamento entre pergunta e observações;
- fontes e cadeia de produção;
- população, corpus e seleção;
- cobertura, vieses e silêncios;
- metadados, identificadores e proveniência;
- governança, reuso, ética e questões legais;
- viabilidade e plano de contingência.

[Atividade completa no notebook](../unidade_02/05_oficina_protocolo_da_base.ipynb)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U02-A10

**Exemplo de entrega.**

**Protocolo-modelo:** comparar atas e cartas disponíveis de 1890–1900, uma ficha por documento. Incluir apenas fontes autorizadas e guardar uma lista de exclusões com motivos.

**Cobertura e documentação:** comparar candidatos e corpus por gênero e grupo. Registrar ID, custódia, acesso, versão e trajetória da ficha.

**Contingência:** cartas com autorização pendente ficam em recorte separado. Comece com dois itens públicos e ajuste a promessa da análise ao que se puder consultar.

---

# Teste de coerência

| Se você afirma… | então mostre… |
|---|---|
| “o corpus responde à pergunta” | correspondência entre unidade, fonte e observação |
| “a seleção é reproduzível” | regras, evidências e casos limítrofes |
| “a lacuna é limitada” | comparação de cobertura e alcance da conclusão |
| “a base é auditável” | dicionário, IDs, versões e proveniência |
| “o reuso é responsável” | condições, autoridade, riscos e manutenção |

---

<!-- _class: atividade -->

# U02-A11 · Revisão por pares

**Modalidade:** duplas · **Em aula:** 12 min
**Produto:** parecer recebido e mudanças justificadas

Localize:

1. uma escolha bem fundamentada;
2. uma exclusão que pode alterar conclusões;
3. um campo ou metadado ambíguo;
4. um risco ético ou legal a verificar;
5. uma afirmação que excede a cobertura.

[Atividade completa no notebook](../unidade_02/05_oficina_protocolo_da_base.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U02-A11

**Força:** o protocolo explica por que cada ficha entra.

**Exclusão:** cartas ainda pendentes podem concentrar certas localidades. Compare a cobertura antes e depois do filtro.

**Campo ambíguo:** separar ano atribuído e ano confirmado. **Risco:** confirmar com o custodiante as condições de divulgação.

**Revisão da conclusão:** limitar o contraste a atas e cartas consultáveis sob os critérios definidos.

---

# Retorno às duas bases iniciais

Não podemos escolher A ou B apenas pelo número de registros.

Precisamos comparar:

- aderência à pergunta e à unidade;
- cadeia de produção e seleção;
- cobertura e mecanismos de ausência;
- documentação e proveniência;
- acesso, autorização e formas de reuso;
- viabilidade e consequências das lacunas.

Uma terceira decisão também é possível: reformular a pergunta.

---

# Síntese do percurso

> Construir uma base é construir o alcance possível do argumento.

- selecionar produz inclusões e exclusões;
- cobertura não equivale automaticamente a representatividade;
- ausências têm origens e consequências diferentes;
- documentação conecta campos, fontes, agentes e transformações;
- FAIR, CARE e *datasheets* tornam visíveis perguntas complementares;
- protocolo é documento vivo, não selo definitivo de qualidade.

---

# Bilhete de saída

Complete individualmente:

> Minha base será adequada se…

> A exclusão que mais pode afetar minhas conclusões é…

> Antes de coletar, ainda preciso consultar ou verificar…

**Produto:** três frases para orientar a revisão do protocolo.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Minha base será adequada se cobrir o período e os gêneros que vou comparar. Excluir cartas pendentes pode reduzir a cobertura de localidades. Antes de coletar, preciso consultar o custodiante e testar o protocolo com duas fichas.”

---

<!-- _class: referencias -->

# Referências — 1/2

- AMERICAN HISTORICAL ASSOCIATION. *Statement on Standards of Professional Conduct*. Washington, DC: AHA, 2023. https://www.historians.org/resource/statement-on-standards-of-professional-conduct/.
- BRASIL. Lei nº 13.709, de 14 de agosto de 2018. *Lei Geral de Proteção de Dados Pessoais*. https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm.
- CARROLL, S. R. et al. The CARE Principles for Indigenous Data Governance. *Data Science Journal*, v. 19, art. 43, 2020. https://doi.org/10.5334/dsj-2020-043.
- GEBRU, T. et al. Datasheets for Datasets. *Communications of the ACM*, v. 64, n. 12, p. 86–92, 2021. https://doi.org/10.1145/3458723.
- RODRIGUES, A. Humanidades digitais e diáspora africana: questões éticas e metodológicas na elaboração de uma base de dados sobre a população escravizada de Mariana (século XVIII). *Estudos Históricos*, v. 33, n. 69, p. 64–87, 2020. https://doi.org/10.1590/S2178-14942020000100005.

---

<!-- _class: referencias -->
<!-- _paginate: false -->

# Referências — 2/2

- AUTORIDADE NACIONAL DE PROTEÇÃO DE DADOS. *Tratamento de dados pessoais para fins acadêmicos e para a realização de estudos e pesquisas: guia orientativo*. Brasília: ANPD, 2023; portal atualizado em 2025. https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-tratamento-de-dados-pessoais-para-fins-academicos-e-para-a-realizacao-de-estudos-e-pesquisas.
- SCHWARTZ, J. M.; COOK, T. Archives, Records, and Power: The Making of Modern Memory. *Archival Science*, v. 2, p. 1–19, 2002. https://doi.org/10.1007/BF02435628.
- TROUILLOT, M.-R. *Silencing the Past: Power and the Production of History*. Boston: Beacon Press, 1995.
- WORLD WIDE WEB CONSORTIUM. *PROV-O: The PROV Ontology*. W3C Recommendation, 2013. https://www.w3.org/TR/prov-o/.
- WILKINSON, M. D. et al. The FAIR Guiding Principles for Scientific Data Management and Stewardship. *Scientific Data*, v. 3, art. 160018, 2016. https://doi.org/10.1038/sdata.2016.18.
