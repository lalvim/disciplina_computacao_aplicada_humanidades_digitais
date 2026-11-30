# Capítulo 3 · Revisão da primeira parte

Rodada editorial interna de 29 de novembro de 2026. A revisão parte da versão `e4bf48c` e registra os ajustes feitos na abertura e nas seções de importação e extração. Foram consultados o [programa da Unidade 3](../../../notes/contexto_disciplina.md#unidade-3--como-transformar-fontes-em-dados-analisáveis), o [manuscrito](../../capitulos/03-transformacao/capitulo.qmd), a edição HTML e os materiais da unidade.

- N00 · [Guia e diagnóstico](../../../unidade_03/00_guia_da_unidade.ipynb)
- N01 · [Formatos, importação e extração](../../../unidade_03/01_formatos_importacao_e_extracao.ipynb)
- N02 · [Estrutura tabular, limpeza e qualidade](../../../unidade_03/02_estrutura_limpeza_e_qualidade.ipynb)
- N03 · [Junções, integração e reprodutibilidade](../../../unidade_03/03_juncoes_integracao_e_reprodutibilidade.ipynb)
- N04 · [Oficina da primeira base processável](../../../unidade_03/04_oficina_base_processavel.ipynb)

## Parecer dos oito perfis

| Perfil e passagem | Evidência e consequência | Correção e conferência |
|---|---|---|
| 01 · Arquitetura, do [catálogo](../../capitulos/03-transformacao/capitulo.qmd#catalogo-da-transformacao) à [referência municipal](../../capitulos/03-transformacao/capitulo.qmd#extrato-municipios) | A passagem dos formatos para os municípios deixava implícita a relação entre as duas classes de identificador. Média. | A abertura agora liga a cópia bruta ao catálogo. A sequência passa da ficha à leitura do identificador em JSON e XML e daí ao código municipal usado na consulta externa. |
| 02 · Rigor, [conferência da importação](../../capitulos/03-transformacao/capitulo.qmd#conferir-a-importacao) | A igualdade de dimensões poderia ser tomada como prova de que uma chave foi preservada. | A amostra de uma linha é o contraexemplo. Testou-se uma referência contendo `00123`. A leitura inferida produz `123` e perde a correspondência, enquanto a leitura textual preserva a chave. No OCR, os denominadores são 32 caracteres e 6 unidades separadas por espaços. |
| 03 · Crítica de fontes, [catálogo](../../capitulos/03-transformacao/capitulo.qmd#catalogo-da-transformacao) e [OCR](../../capitulos/03-transformacao/capitulo.qmd#ocr) | O catálogo, o recorte de metadados e o texto disponível registram coisas distintas. Uma contagem de fichas pode ser confundida com uma contagem de textos. | A ficha D003, o `null` no JSON e a ausência do identificador no recorte XML permitem distinguir descrição, disponibilidade e recorte. O capítulo explicita a simulação, separa os códigos reais do IBGE e identifica as trocas preparadas da saída degradada. |
| 04 · Didática, [OCR](../../capitulos/03-transformacao/capitulo.qmd#ocr) e aplicação ao projeto | O convite para observar O e zero era genérico. O inventário da fonte pedia um teste sem dar uma devolutiva trabalhada. Média. | A pergunta aponta para dois caracteres nas imagens. A atividade compara uma página com camada textual e uma página só em imagem, com resposta comentada e critérios diferentes para busca e citação. |
| 05 · Reprodutibilidade, [leitura dos metadados e textos](../../capitulos/03-transformacao/capitulo.qmd#ler-metadados-e-textos) | A primeira versão descrevia JSON, XML e TXT sem mostrar como recuperar os elementos. Média. | O Código 3.2 lê as três entradas e a Tabela 3.3 mostra a saída. Os cinco exemplos foram executados com Python 3.10.12, pandas 2.3.3, openpyxl 3.1.5 e pypdf 5.9.0 a partir do diretório do capítulo renderizado. |
| 06 · Edição acadêmica, [formatos](../../capitulos/03-transformacao/capitulo.qmd#formatos-e-importacao) e [OCR](../../capitulos/03-transformacao/capitulo.qmd#ocr) | Era necessário diferenciar a documentação do CSV da origem do formato e facilitar o acesso à pesquisa sobre OCR. | A RFC 4180 e o arquivo histórico da ECMA-376 sustentam os marcos de 2005 e 2006. O link de Hill e Hengchen leva ao repositório da Universidade de Helsinque, com acesso ao manuscrito aceito. |
| 07 · Edição digital, figuras, tabelas e dados | A célula vazia precisava de uma descrição que pudesse ser lida com a tabela. | A legenda identifica a ausência de contagem em D003. Conferiram-se as legendas e remissões de 7 figuras, 6 tabelas e 5 códigos, bem como os destinos dos arquivos, os textos alternativos e a hierarquia no HTML do Quarto 1.11.9. |
| 08 · Cobertura, [primeira parte](../../capitulos/03-transformacao/capitulo.qmd#dados-e-transformacoes) e [próximas etapas](../../capitulos/03-transformacao/capitulo.qmd#preparacao-da-base) | Os procedimentos de N02, N03 e N04 ainda estão sobretudo no roteiro. A simples menção limita o que o estudante pode aprender pelo livro. | A matriz localiza o desenvolvimento necessário. A leitura trabalhada de JSON, XML e TXT e a devolutiva do inventário foram incorporadas nesta rodada. |

Na execução, o CSV e o XLSX tiveram 8 linhas e 7 colunas. A leitura recuperou 3 identificadores do JSON, 2 do XML e uma linha do TXT. O extrato do IBGE apresentou 4 municípios e o PDF devolveu a linha da página 1. Na comparação de OCR, a saída degradada apresentou 3 substituições, com CER de 9,4% e WER de 50,0%. As tabelas renderizadas foram comparadas com essas saídas.

## Matriz de cobertura

P indica o item do programa. As localizações planejadas partem do [roteiro do capítulo](../../capitulos/03-transformacao/capitulo.qmd#preparacao-da-base).

| Conteúdo | Origem | Evidência no manuscrito | Estado e encaminhamento |
|---|---|---|---|
| Unidade da linha e da coluna | P1, N02 `1 | [Catálogo](../../capitulos/03-transformacao/capitulo.qmd#catalogo-da-transformacao) define a ficha como unidade. | Parcial. Trabalhar observações, variáveis e unidades diferentes na seção de estruturação. |
| Formatos, marcos, leitores, separador, aba e tipos | P2, N01 linha do tempo e `1 | [Formatos](../../capitulos/03-transformacao/capitulo.qmd#formatos-e-importacao) compara estruturas e executa a importação de CSV e XLSX com um teste de chave. | Coberto. |
| Objetos, atributos, hierarquia e codificação de texto | P2, N01 `1, N03 `2.1 | [Metadados e textos](../../capitulos/03-transformacao/capitulo.qmd#ler-metadados-e-textos) lê JSON, XML e TXT e compara a cobertura. | Coberto. |
| PDF textual ou imagem, ordem de leitura e amostra de conferência | P2–P3, N01 `3 | [Extração de PDF](../../capitulos/03-transformacao/capitulo.qmd#extracao-pdf-e-ocr) diagnostica e recupera uma página. | Coberto. |
| OCR e avaliação por CER e WER | P4, N01 `4 | [OCR](../../capitulos/03-transformacao/capitulo.qmd#ocr) compara imagens, saídas e taxas com a referência e discute o efeito do erro na busca. | Coberto. |
| Base pública, cópia local, identificadores e proveniência | P5, N01 `2 | [Extrato municipal](../../capitulos/03-transformacao/capitulo.qmd#extrato-municipios) lê a cópia e o registro de proveniência e discute os limites históricos. | Coberto. |
| Passagem de largo para longo e conferência das ocorrências | P6, N02 `2, N03 `2.4 | Prevista no roteiro. | Ausente. Trabalhar as mudanças de unidade, a extração de tema e período e os testes. |
| Limpeza e versões normalizadas de nomes e categorias | P7–P8, N02 `3, N00 camadas | [Preservação](../../capitulos/03-transformacao/capitulo.qmd#dados-e-transformacoes) justifica manter a grafia recebida. | Parcial. Executar a normalização em coluna derivada, com mapa de categorias e log. |
| Precisão de datas e padronização de códigos | P8, N02 `4 | [Catálogo](../../capitulos/03-transformacao/capitulo.qmd#catalogo-da-transformacao) distingue ano e mês desconhecido. A importação preserva códigos como texto. | Parcial. Mostrar regras de leitura de datas e códigos, representação derivada e casos inválidos. |
| Duplicação e critério de confirmação | P9, N02 `5, N04 `4 | [Tabela de fichas](../../capitulos/03-transformacao/capitulo.qmd#tbl-u03-fichas) permite comparar duas fichas suspeitas. | Parcial. Ensinar detecção, sinalização e conferência antes de excluir. |
| Ausência, razão e distinção de zero | P10, N02 `4, N04 `4 | [Catálogo](../../capitulos/03-transformacao/capitulo.qmd#catalogo-da-transformacao) apresenta contagem ausente e texto indisponível. | Parcial. Registrar e testar razões de ausência e diferenciar zero, desconhecido e inaplicável. |
| Junções, cardinalidade e auditoria de correspondências e contagens | P11, N03 `1 e A04, N04 `5 | Previstas no roteiro. | Ausente. Executar junção municipal e testar multiplicação e chaves sem correspondência. |
| Integração entre textos, documentos, temas e indicadores | P12, N03 `2, N04 `5 | [Metadados](../../capitulos/03-transformacao/capitulo.qmd#ler-metadados-e-textos) mostram a diferença entre ficha, texto e tema. | Parcial. Modelar tabelas e chaves, preservar fichas sem texto e reconstruir os produtos. |
| Organização, relatório, intermediários, derivados e execução em ordem | P13, N00 camadas, N02 `6, N03 `3 | [Preservação](../../capitulos/03-transformacao/capitulo.qmd#dados-e-transformacoes) explica as três camadas. | Parcial. Mostrar ordem de execução, relatório, verificação de integridade e arquivos gerados. |
| Diagnóstico e inventário técnico por fonte | N00 A01, N01 A02, N04 `1–2 | A aplicação ao projeto pede parâmetros, teste e saída, com devolutiva sobre dois tipos de página. | Coberto. |
| Log de transformação, plano de integração e primeira entrega auditável | Produto da unidade, N02 A03, N03 A04, N04 A05–A06 | Produto anunciado no roteiro. | Ausente. Desenvolver oficina, testes, rubrica, limites e revisão entre pares. |

A matriz tem 6 linhas cobertas, 7 parciais e 3 ausentes. Ela inclui os 13 itens do programa e o produto da unidade.

## Inventário visual

| Origem | Ilustração | Destino e estado |
|---|---|---|
| N00 | `00_abertura_conceitual.png` | [Figura 3.1](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-abertura), conferida. |
| N00 | `00_percurso_unidade.svg` | [Figura 3.2](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-percurso), conferida. |
| N01 | `01_linha_tempo_formatos.svg` | [Figura 3.3](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-cronologia), conferida. |
| N01 | `01_formatos_estruturas.svg` | [Figura 3.4](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-estrutura), conferida. |
| N01 | `01_pdf_texto_imagem_ocr.svg` | [Figura 3.5](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-pdf), conferida. |
| N01 | `pagina_digitalizada.png` | [Figura 3.6](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-ocr-limpa), conferida. |
| N01 | `pagina_digitalizada_degradada.png` | [Figura 3.7](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-ocr-degradada), conferida. |
| N02 | `02_largo_longo.svg` | Pendente na seção de transformação tabular. |
| N02 | `02_transformacao_rastreavel.svg` | Pendente na seção de limpeza e registro. |
| N03 | `03_cardinalidades.svg` | Pendente na seção de junções. |
| N03 | `03_modelo_relacional_base.svg` | Pendente na seção de integração. |
| N04 | `04_pacote_processavel.svg` | Pendente na oficina da primeira base. |

## Decisão

Primeira parte aprovada para leitura-piloto com pendências. Para fechar o capítulo, concluir as etapas de estruturação, limpeza, integração e oficina, incorporar as cinco figuras correspondentes e reaplicar os oito perfis. A inspeção desta rodada foi feita no HTML e nos arquivos distribuídos. Os testes manuais de ampliação, teclado e leitor de tela ficam pendentes.
