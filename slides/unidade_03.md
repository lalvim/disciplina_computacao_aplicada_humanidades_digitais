---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 3"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 3

## Transformação de fontes em dados analisáveis

**Problema orientador:** como preparar documentos e registros produzidos em formatos diferentes sem apagar sua origem, incerteza e estrutura?

[Capítulo no livro](../livro/capitulos/03-transformacao/capitulo.qmd) · [Guia e notebooks](../unidade_03/README.md)

---

# Agenda

1. Reconhecer formatos e possibilidades de ação
2. Distinguir extração textual e OCR
3. Organizar unidades, tabelas e representações
4. Normalizar sem sobrescrever os originais
5. Integrar tabelas com chaves e cardinalidades
6. Produzir uma base processável e reproduzível

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- inventariar formato, estrutura, versão e proveniência;
- importar CSV, XLSX, JSON, XML, TXT e PDF de modo consciente;
- avaliar OCR em relação a uma finalidade;
- distinguir tabelas largas e longas;
- representar datas, códigos, ausências e duplicatas;
- declarar e auditar chaves, junções e cardinalidades;
- entregar uma base processável ligada aos dados brutos.

---

# O percurso da unidade

![w:1110 centralizada Fontes e formatos passam por estruturação, transformação e integração até formar uma base processável, com retorno por auditoria.](../unidade_03/imagens/00_percurso_unidade.svg)

Auditar pode obrigar a retornar à importação, à regra ou até à fonte.

---

<!-- _class: exemplo -->

# Conjunto fictício: fontes e formatos

- **Oito registros documentais** aparecem em CSV, XLSX, JSON e XML.
- Dois textos, um PDF textual e páginas digitalizadas permitem experimentar OCR.
- Uma tabela larga contém indicadores por tema e período.
- Um extrato didático de códigos municipais apoia a integração de tabelas.

Os conteúdos documentais são simulados. Os formatos e problemas técnicos são reais;
os casos não constituem evidência histórica.

---

# Como os arquivos se relacionam

```text
dados/brutos → dados/intermediarios → dados/derivados
```

- `catalogo_messy.*`: entrada deliberadamente inconsistente;
- [`catalogo_normalizado.csv`](../unidade_03/dados/intermediarios/catalogo_normalizado.csv): limpeza preservando valores originais;
- [`documentos_processaveis.csv`](../unidade_03/dados/derivados/documentos_processaveis.csv): oito registros integrados;
- [`documentos_temas.csv`](../unidade_03/dados/derivados/documentos_temas.csv) e [`indicadores_longos.csv`](../unidade_03/dados/derivados/indicadores_longos.csv): tabelas derivadas.

Cada transformação deve permitir retorno ao arquivo e ao valor de origem.

---

<!-- _class: exemplo -->

# Entradas brutas: catálogo e texto

<div class="duas-colunas">

<div>

### [`catalogo_messy.csv`](../unidade_03/dados/brutos/catalogo_messy.csv) / `.xlsx`

| id | título | data | gênero |
|---|---|---|---|
| D001 | ` Jornal Aurora ` | 1890-01-05 | Editorial |
| D002 | gazeta popular | 06/02/1891 | notícia |
| D003 | Correio do Vale | 1892 | Carta |

Cada linha é um documento; quatro das sete colunas são mostradas. CSV e XLSX
contêm o mesmo catálogo inconsistente.

</div>

<div>

### [`D001.txt`](../unidade_03/dados/brutos/D001.txt)

| Unidade | Conteúdo |
|---|---|
| documento D001 | “A escola noturna foi apresentada como sinal de progresso.” |

O TXT não possui campos tabulares: o quadro explicita sua unidade de conteúdo.

</div>

</div>

---

<!-- _class: exemplo -->

# Da tabela intermediária à processável

<div class="duas-colunas">

<div>

### [`catalogo_normalizado.csv`](../unidade_03/dados/intermediarios/catalogo_normalizado.csv)

| id | município_chave | gênero_padronizado | ano |
|---|---|---|---:|
| D001 | sao paulo | editorial | 1890 |
| D002 | sao paulo | notícia | 1891 |
| D003 | belo horizonte | carta | 1892 |

É uma tabela intermediária: preserva valores originais e acrescenta campos
normalizados.

</div>

<div>

### [`documentos_processaveis.csv`](../unidade_03/dados/derivados/documentos_processaveis.csv)

| id | município IBGE | UF | texto abreviado |
|---|---|---|---|
| D001 | São Paulo | SP | “A escola noturna…” |
| D002 | São Paulo | SP | “O jornal discutiu…” |
| D003 | Belo Horizonte | MG | — |

É um derivado integrado; quatro das 21 colunas são mostradas.

</div>

</div>

---

<!-- _class: exemplo -->

# Dois derivados, duas unidades de observação

<div class="duas-colunas">

<div>

### [`documentos_temas.csv`](../unidade_03/dados/derivados/documentos_temas.csv)

| id_documento | tema |
|---|---|
| D001 | educação |
| D001 | progresso |
| D002 | trabalho |

Cada linha representa uma relação documento–tema.

</div>

<div>

### [`indicadores_longos.csv`](../unidade_03/dados/derivados/indicadores_longos.csv)

| id_documento | tema | período | ocorrências |
|---|---|---:|---:|
| D001 | educacao | 1890 | 3 |
| D002 | educacao | 1890 | 0 |
| D003 | educacao | 1890 | 2 |

Cada linha representa um indicador de tema em um documento e período.

</div>

</div>

---

<!-- _class: exemplo -->

# Antes da teoria: a mesma informação?

<div class="tres-colunas">

<div class="cartao">

### CSV

`D001;1890;Editorial`

</div>

<div class="cartao">

### JSON

`{"id":"D001",`  
`"temas":[...]}`

</div>

<div class="cartao">

### PDF

Uma página com título, colunas, imagem e camada textual.

</div>

</div>

<br>

> Ler os três arquivos exige a mesma operação? O que cada formato preserva?

---

# Transformar não é apagar a fonte

<div class="duas-colunas">

<div>

![w:570 centralizada Fontes variadas entram em uma bancada de transformação; originais permanecem preservados e fios de proveniência ligam os derivados às fontes.](../unidade_03/imagens/00_abertura_conceitual.png)

<p class="fonte">Ilustração conceitual; não representa um acervo real.</p>

</div>

<div>

Precisamos:

- reconhecer a estrutura de cada entrada;
- escolher leitores e parâmetros;
- preservar os arquivos recebidos;
- registrar regras e incertezas;
- testar transformações e relações;
- produzir derivados reconstruíveis.

</div>

</div>

---

<!-- _class: atividade -->

# U03-A01 · Diagnóstico

**Modalidade:** individual · **Em aula:** 8 min
**Produto:** hipóteses iniciais registradas no Notebook 00

Para uma fonte do seu projeto, responda:

1. qual é o formato do arquivo?
2. o que uma linha, página ou objeto representa?
3. o original será preservado onde?
4. que transformação parece necessária?
5. como você verificaria se ela funcionou?

[Atividade completa no notebook](../unidade_03/00_guia_da_unidade.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U03-A01

**Resposta-modelo:** tenho uma página digitalizada em PDF, que representa uma página de jornal e pode conter várias matérias.

Mantenho o original em `dados/brutos/`. Extraio o texto existente ou aplico OCR conforme o diagnóstico da página.

Confiro uma amostra à vista da imagem, com atenção a nomes, datas, ordem de leitura e ligação entre o trecho e a página.

---

<!-- _class: divisor -->

# 1 · Formatos não são recipientes neutros

## Estrutura e possibilidades de ação

---

# *Affordance*: possibilidades de ação

Neste contexto, *affordance* designa as ações que um formato **facilita,
dificulta ou condiciona**.

- CSV favorece intercâmbio de tabelas planas;
- XLSX comporta abas, fórmulas e formatação;
- JSON e XML expressam hierarquias;
- TXT não declara como interpretar seu conteúdo;
- PDF privilegia apresentação de página.

A extensão orienta o leitor inicial, mas não garante conteúdo ou qualidade.

---

# Comparação rápida

| Formato | Estrutura predominante | Uso frequente | Atenção |
|---|---|---|---|
| CSV | tabela plana | intercâmbio e análise | separador, encoding, tipos |
| XLSX | pasta de planilhas | trabalho de escritório | aba, fórmulas, formatação |
| JSON | objetos e listas | APIs e dados hierárquicos | níveis e listas aninhadas |
| XML | elementos em árvore | intercâmbio e validação | namespaces e esquema |
| TXT | sequência de caracteres | texto simples | encoding e convenção externa |
| PDF | páginas | distribuição visual | texto, imagem e ordem de leitura |

---

<!-- _class: alerta -->

# “Abriu sem erro” não basta

Uma importação pode executar e ainda interpretar incorretamente:

- o separador;
- o encoding;
- a planilha do XLSX;
- os níveis de JSON ou XML;
- códigos como números;
- datas incompletas como datas exatas.

Compare a saída com a estrutura esperada e registre os parâmetros usados.

---

<!-- _class: exemplo -->

# Base pública sem depender da rede

O material preserva localmente um pequeno extrato dos códigos municipais do
IBGE e, em outro arquivo, registra:

- fonte e endereço de origem;
- data de acesso;
- recorte conservado;
- ressalvas de reutilização.

A cópia permite repetir a aula; a proveniência permite compreender e atualizar
a cópia.

<p class="fonte">IBGE, Códigos dos Municípios.</p>

---

<!-- _class: exemplo -->

# Como é o extrato local do IBGE?

### [`extrato_codigos_municipios_ibge.csv`](../unidade_03/dados/brutos/extrato_codigos_municipios_ibge.csv)

| codigo_municipio | nome_municipio_ibge | UF |
|---|---|---|
| 3550308 | São Paulo | SP |
| 3106200 | Belo Horizonte | MG |
| 3304557 | Rio de Janeiro | RJ |

Cada linha representa um município. O código parece número, mas funciona como
**identificador** e deve ser lido como texto.

---

<!-- _class: exemplo -->

# PDF: texto ou imagem?

![w:1110 centralizada Um PDF passa pelo teste de texto selecionável; a rota segue para extração textual ou OCR e ambas exigem avaliação contra a página.](../unidade_03/imagens/01_pdf_texto_imagem_ocr.svg)

OCR não é sinônimo de “abrir PDF”. Primeiro diagnosticamos o objeto.

---

# Extração textual não é OCR

<div class="duas-colunas">

<div class="cartao">

### Extração

Recupera caracteres já codificados no PDF. Pode preservar texto, mas errar
ordem, colunas e hifenização.

</div>

<div class="cartao">

### OCR

Estima caracteres a partir dos pixels. Depende de resolução, ruído, inclinação,
layout, fonte e idioma.

</div>

</div>

Nos dois casos, compare a saída com a página.

---

# O mesmo texto em duas condições

<div class="duas-colunas">

<div>

![w:500 centralizada Linha tipográfica sintética limpa usada no experimento de OCR.](../unidade_03/dados/brutos/pagina_digitalizada.png)

**Imagem limpa**

</div>

<div>

![w:500 centralizada A mesma linha sintética degradada por redução, inclinação, desfoque e marcas.](../unidade_03/dados/brutos/pagina_digitalizada_degradada.png)

**Imagem degradada**

</div>

</div>

<p class="fonte">Entradas sintéticas didáticas; não são documentos históricos.</p>

---

# OCR é uma hipótese de transcrição

| Condição | Saída |
|---|---|
| referência | `ESCOLA NOTURNA E TRABALHO — 1890` |
| imagem limpa | `ESCOLA NOTURNA E TRABALHO — 1890` |
| imagem degradada | `ESC0LA NOTURNA E TRABALH0 — 189O` |

Trocas entre `O` e `0` podem alterar busca, frequências, nomes e datas. A saída
precisa estar ligada à imagem, ferramenta, parâmetros e avaliação.

<p class="fonte">Tesseract User Manual; Hill e Hengchen (2019).</p>

---

<!-- _class: exemplo -->

# Veja onde a transcrição se afastou da referência

Imagine que o OCR tenha lido “ESC0LA”. Alinhe primeiro as duas versões para localizar a diferença.

![centralizada w:1100 Os seis caracteres de ESCOLA e ESC0LA são alinhados e só O foi substituído pelo dígito zero. A taxa de erro por caractere é um sexto.](imagens/unidade_03/05_alinhar_ocr.svg)

---

# Como quantificar o erro de OCR?

![bg right:40% contain A imagem de uma página passa por OCR e produz texto que deve ser comparado à transcrição de referência.](../unidade_03/imagens/01_pdf_texto_imagem_ocr.svg)

$$
\mathrm{CER}=\frac{S_c+D_c+I_c}{N_c}
\qquad
\mathrm{WER}=\frac{S_w+D_w+I_w}{N_w}
$$

- $S$: substituições; $D$: exclusões; $I$: inserções;
- $N$: caracteres ou palavras na transcrição de referência;
- zero significa coincidência com a referência avaliada.

Em “ESC0LA”, o CER é 1/6. Na página degradada, o WER é $3/6=0{,}5$.

---

<!-- _class: divisor -->

# 2 · Organizar sem apagar

## Estrutura tabular, limpeza e qualidade

---

# Linha e coluna expressam um modelo

Princípio inicial:

- uma variável por coluna;
- uma observação por linha;
- um tipo de unidade por tabela;
- um valor por célula, quando possível.

Isso facilita seleção e junção, mas não determina sozinho a ontologia correta.
Documentos, pessoas, lugares e relações podem exigir tabelas diferentes.

<p class="fonte">Wickham (2014).</p>

---

# Separar tabelas pode preservar relações

<div class="tres-colunas">

<div class="cartao">

### Documentos

Uma linha por documento.

</div>

<div class="cartao">

### Pessoas

Uma linha por pessoa identificada.

</div>

<div class="cartao">

### Participações

Uma linha por relação pessoa–documento.

</div>

</div>

Separar não significa desconectar: chaves mantêm as relações sem repetir todos
os atributos.

---

<!-- _class: exemplo -->

# Largo e longo mudam a unidade da linha

![w:1100 centralizada Uma tabela larga com uma linha por documento vira tabela longa com uma linha por documento, tema e período.](../unidade_03/imagens/02_largo_longo.svg)

`melt` não muda apenas a aparência. A linha deixa de ser “um documento” e passa
a ser “uma combinação documento–tema–período”.

---

# O mesmo valor, outra organização

**Largo**

| ID | educação_1890 | trabalho_1890 |
|---|---:|---:|
| D001 | 3 | 1 |

**Longo**

| ID | tema | período | ocorrências |
|---|---|---:|---:|
| D001 | educação | 1890 | 3 |
| D001 | trabalho | 1890 | 1 |

Nenhum novo indicador foi calculado; a unidade da linha foi explicitada.

---

# Preserve o original; crie uma chave de comparação

| Campo original | Chave normalizada |
|---|---|
| ` Jornal Aurora ` | `jornal aurora` |
| `JORNAL AURORA` | `jornal aurora` |
| `São  Paulo` | `sao paulo` |

A chave normalizada facilita comparação de grafias. Ela não é necessariamente a
chave identificadora de uma tabela e não deve substituir automaticamente o valor
original nem apagar distinções relevantes.

<p class="fonte">Rawson e Muñoz (2019); Van Hooland, Verborgh e De Wilde (2013).</p>

---

# Códigos, ausências e tipos

- código municipal deve ser texto, não número para cálculo;
- `0` não é sinônimo de ausência;
- vazio pode significar “não contado”, “não aplicável” ou “desconhecido”;
- a razão da ausência deve ser registrada quando possível;
- conversões que falham precisam ser contadas e examinadas.

O tipo de dado é também uma afirmação sobre o significado do campo.

---

<!-- _class: exemplo -->

# Duplicata ou nova edição?

| ID | título | data | município | palavras |
|---|---|---|---|---:|
| D006 | Correio do Vale | 1900-08-20 | Belo Horizonte | 420 |
| D006-copia | Correio do Vale | 20/08/1900 | Belo horizonte | 420 |

A semelhança produz um **candidato**. A revisão documental decide se devemos
manter, relacionar, fundir ou excluir.

Remover por título isolado poderia apagar edições legítimas.

---

<!-- _class: atividade -->

# U03-A03 · Log de transformação

**Modalidade:** individual · **Em aula:** 15 min
**Produto:** log vinculado à tabela intermediária

| Campo | Problema | Regra | Justificativa | Afetados | Teste | Reversível? |
|---|---|---|---|---:|---|---|
| … | … | … | … | … | … | … |

Explique também qual distinção cada regra pode apagar e quem responde pela
decisão.

[Atividade completa no notebook](../unidade_03/02_estrutura_limpeza_e_qualidade.ipynb)

---

<!-- _class: gabarito -->

# Gabarito · U03-A03

**Exemplo de log para o campo de data**

| Elemento | Registro |
|---|---|
| Problema | Algumas fontes trazem dia completo e outras só o ano. |
| Regra e justificativa | Preserve o valor bruto. Normalize datas válidas e registre a precisão em campo separado. Assim, o recorte mensal pode distinguir meses conhecidos e desconhecidos. |
| Casos afetados | Registre IDs e total de linhas normalizadas ou encaminhadas para revisão. |
| Teste | “1892” preserva o ano e deixa o mês desconhecido. Uma data impossível gera pendência. |
| Reversibilidade | Guarde o valor bruto e a versão da regra. Registre quem aprovou a mudança. |

---

<!-- _class: divisor -->

# 3 · Integrar sem fabricar casos

## Chaves, cardinalidades e auditoria

---

# Uma chave identifica uma linha

Na tabela de documentos, `id_documento` é uma **chave primária** quando:

- cada documento possui um valor;
- o valor não se repete;
- o identificador permanece estável;
- duas pessoas não recebem o mesmo código por engano.

| `id_documento` | Situação |
|---|---|
| D001 | identificador válido |
| D002 | identificador válido |
| D002 | duplicação: exige investigação |

Título ou nome raramente é uma boa chave: pode variar, repetir ou mudar.

---

# A chave estrangeira cria a ligação

**Documentos** — uma linha por documento

| `id_documento` | `codigo_municipio` |
|---|---|
| D001 | 3550308 |
| D002 | 3304557 |
| D003 | 9999999 |

**Municípios** — uma linha por município

| `codigo_municipio` | `nome_oficial` |
|---|---|
| 3550308 | São Paulo |
| 3304557 | Rio de Janeiro |

`codigo_municipio` liga as tabelas sem transformar município em atributo repetido.

---

<!-- _class: exemplo -->

# Uma chave liga duas tabelas

Escolha um documento da tabela da esquerda. Use o código municipal para procurar sua linha na tabela de referência.

![centralizada w:1100 D001 com código 3550308 encontra São Paulo. D003 com código sem par permanece com nome municipal ausente.](imagens/unidade_03/06_juncao_por_chave.svg)

---

<!-- _class: exemplo -->

# Junção: procurar a chave e acrescentar colunas

Uma junção à esquerda parte de cada documento, procura o mesmo código na tabela de
municípios e acrescenta o nome encontrado:

| `id_documento` | `codigo_municipio` | `nome_oficial` | resultado |
|---|---|---|---|
| D001 | 3550308 | São Paulo | correspondência |
| D002 | 3304557 | Rio de Janeiro | correspondência |
| D003 | 9999999 | ausente | sem correspondência |

D003 permanece porque a tabela da esquerda define as unidades preservadas. A
ausência torna-se uma questão para auditoria, não uma linha descartada em silêncio.

---

# O tipo de junção responde “o que preservar?”

| Tipo | Mantém | No exemplo |
|---|---|---|
| `left` | todas as linhas de documentos | mantém D003 sem nome |
| `inner` | somente chaves presentes nos dois lados | remove D003 |
| `right` | todas as linhas de municípios | pode incluir município sem documento |
| `outer` | todas as linhas dos dois lados | explicita todas as não correspondências |

Não escolha pelo resultado mais “limpo”. Escolha pelas unidades que a pergunta e o
desenho exigem preservar.

---

<!-- _class: exemplo -->

# Uma junção pode multiplicar documentos

Se D001 aparece duas vezes na tabela de temas e duas vezes em outra tabela de
relações, uma junção muitos-para-muitos pode produzir quatro linhas.

| Documento | Tema | Relação |
|---|---|---|
| D001 | educação | A |
| D001 | educação | B |
| D001 | progresso | A |
| D001 | progresso | B |

Uma soma posterior pode dar peso quatro a um único documento.

---

<!-- _class: exemplo -->

# Uma ficha deve encontrar quantos municípios?

A coluna do código municipal aparece em muitas fichas. Na referência do IBGE, cada código deve aparecer **uma vez**.

1. Compare a quantidade de fichas antes e depois da junção.
2. Liste os códigos sem correspondência e conserve as fichas para conferência.
3. Se uma ficha duplicou, verifique também a unicidade da referência.

[Auditoria com o extrato didático do IBGE](../livro/capitulos/03-transformacao/capitulo.qmd#auditar-juncao-municipal) · [A mesma junção em SQL](../livro/capitulos/03-transformacao/capitulo.qmd#juncao-sql)

[Outra aplicação: variantes de poemas em TEI](../livro/capitulos/15-aplicacoes/capitulo.qmd#letras-tei)

---

# Audite antes e depois

| Verificação | Problema detectável |
|---|---|
| linhas antes × depois | multiplicação ou remoção |
| IDs únicos antes × depois | perda da identidade dos casos |
| `left_only` | chaves sem correspondência |
| `right_only` | referência não utilizada |
| duplicação na chave | cardinalidade incompatível |

Não descarte automaticamente uma não correspondência: ela pode indicar código
inválido, cobertura incompleta ou mudança histórica.

---

# O JSON orienta a integração

```json
{
  "id_documento": "D001",
  "arquivo_texto": "D001.txt",
  "temas": ["educação", "progresso"]
}
```

Antes de juntar, o registro informa qual texto procurar e quantas relações
temáticas produzir. `id_documento` preserva o vínculo comum.

---

<!-- _class: exemplo -->

# Cada tema da lista vira uma linha

Na lista de metadados, um documento pode ter vários temas. A tabela de relações guarda um par documento–tema em cada linha.

![centralizada w:1100 D001 tem os temas educação e progresso e gera duas linhas. D002 tem trabalho e gera uma linha. A tabela central continua com um registro por documento.](imagens/unidade_03/07_lista_de_temas.svg)

---

# De lista a tabela de relações

```python
for item in metadados:
    for tema in item["temas"]:
        linhas_temas.append({
            "id_documento": item["id_documento"],
            "tema": tema,
        })
```

O primeiro percurso visita documentos; o segundo cria uma linha para cada tema.
Ele não duplica a entidade documento na tabela central.

---

# Ausência de texto não apaga o documento

A tabela central tem oito documentos. Nesta versão, apenas D001 e D002 possuem
arquivo textual.

Uma junção `left`:

- mantém os oito documentos;
- acrescenta texto quando disponível;
- registra ausência nos demais;
- permite medir cobertura textual.

Excluir automaticamente seis linhas confundiria “documento sem texto nesta
versão” com “documento inexistente”.

---

# Testes traduzidos em perguntas

| Teste | Pergunta em linguagem comum |
|---|---|
| IDs únicos | cada linha central é um documento diferente? |
| linhas preservadas | alguma junção fabricou ou removeu documentos? |
| integridade referencial | todo tema aponta para documento existente? |
| arquivos esperados | os três produtos foram gravados? |

Teste automatizado verifica uma condição declarada; não substitui revisão
substantiva.

---

<!-- _class: divisor -->

# 4 · Oficina: primeira base processável

## Um pacote, não apenas um CSV

---

<!-- _class: atividade -->

# U03-A05 · Produto da oficina

**Modalidade:** desenvolvimento individual · **Em aula:** 45 min
**Produto:** primeira base processável do projeto

Entregue:

- inventário das entradas e ambiente;
- código de importação e transformação;
- base e tabelas relacionais derivadas;
- log e relatório de qualidade;
- testes e ficha de proveniência;
- erros conhecidos e casos pendentes.

Nunca altere os arquivos brutos.

[Atividade completa no notebook](../unidade_03/04_oficina_base_processavel.ipynb)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U03-A05

**Exemplo de entrega.**

**Entrega-modelo:** catálogo e textos brutos preservados, ambiente documentado e código que gera fichas e uma tabela de documentos–temas.

**Validação:** testar unicidade das chaves, mesma quantidade de fichas em uma junção muitos-para-um e recuperação de um texto pelo ID original.

**Pendências:** datas ambíguas ficam sinalizadas. O log identifica o arquivo, a regra e os casos afetados. O README indica como reconstruir a base.

---

# Retorno ao exemplo inicial

CSV, JSON e PDF não são três recipientes equivalentes.

Agora sabemos perguntar:

- que estrutura e possibilidade de ação cada um oferece?
- qual leitor e quais parâmetros preservam essa estrutura?
- o texto foi extraído ou reconhecido por OCR?
- qual unidade cada tabela representa?
- que transformação e relação produziram o derivado?
- como retornar do resultado à fonte?

---

# Bilhete de saída

Complete individualmente:

> A transformação mais arriscada do meu projeto é…

> O teste que pode revelar esse risco é…

> Para retornar do derivado à fonte, preciso preservar…

**Produto:** três frases para acompanhar a base processável.

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“A junção do catálogo com a tabela territorial é minha transformação mais arriscada. Testarei a unicidade do código de referência e compararei as contagens antes e depois. Para auditar o derivado, guardarei as chaves originais, a regra da junção e a lista dos casos sem correspondência.”

---

<!-- _class: referencias -->

# Referências — 1/2

- HILL, M. J.; HENGCHEN, S. Quantifying the Impact of Dirty OCR on Historical Text Analysis. *Digital Scholarship in the Humanities*, v. 34, n. 4, p. 825–843, 2019. https://doi.org/10.1093/llc/fqz024.
- RAWSON, K.; MUÑOZ, T. Against Cleaning. In: GOLD, M. K.; KLEIN, L. F. (org.). *Debates in the Digital Humanities 2019*. University of Minnesota Press, 2019. https://dhdebates.gc.cuny.edu/read/untitled-f2acf72c-a469-49d8-be35-67f9ac1e3a60/section/07154de9-4903-428e-9c61-7a92a6f22e51.
- VAN HOOLAND, S.; VERBORGH, R.; DE WILDE, M. Cleaning Data with OpenRefine. *Programming Historian*, n. 2, 2013. https://doi.org/10.46430/phen0023.
- WICKHAM, H. Tidy Data. *Journal of Statistical Software*, v. 59, n. 10, p. 1–23, 2014. https://doi.org/10.18637/jss.v059.i10.
- IBGE. *Códigos dos Municípios*. https://www.ibge.gov.br/explica/codigos-dos-municipios.php.

---

<!-- _class: referencias -->
<!-- _paginate: false -->

# Referências — 2/2

- ECMA INTERNATIONAL. *ECMA-404: The JSON Data Interchange Syntax*. 2013; e *ECMA-376: Office Open XML File Formats*. 2006.
- IETF. *RFC 4180: Common Format and MIME Type for CSV Files*. 2005. https://www.rfc-editor.org/rfc/rfc4180.
- LIBRARY OF CONGRESS. *Sustainability of Digital Formats*. https://www.loc.gov/preservation/digital/formats/.
- PANDAS DEVELOPMENT TEAM. *User Guide: IO tools, missing data, merge and reshaping*. https://pandas.pydata.org/docs/user_guide/.
- PYPDF. *Extract Text from a PDF*. https://pypdf.readthedocs.io/en/stable/user/extract-text.html.
- TESSERACT OCR. *Tesseract User Manual*; *Improving the Quality of the Output*. https://tesseract-ocr.github.io/tessdoc/.
- W3C. *HTML 2.0 — Acknowledgments*; *XML 1.0 Recommendation*. https://www.w3.org/.
- YAML. *YAML 1.0 Working Draft*. 2001. https://yaml.org/spec/history/2001-06-16.html.
