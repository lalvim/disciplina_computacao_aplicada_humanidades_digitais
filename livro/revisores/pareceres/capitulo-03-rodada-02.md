# Capítulo 3 · Revisão integral e matriz de cobertura

Rodada editorial interna de 29 de novembro de 2026. A ementa e os notebooks foram conferidos na versão `e4bf48c`. A [primeira rodada](capitulo-03-rodada-01.md) documenta a revisão da abertura, da importação e da extração. Esta rodada cobre o [capítulo completo](../../capitulos/03-transformacao/capitulo.qmd), os onze exemplos em Python e os arquivos distribuídos na edição HTML.

## Aplicação dos perfis

| Perfil e local | Evidência, correção e verificação |
|---|---|
| Arquitetura e voz autoral | O percurso liga o identificador da abertura à recuperação de texto, à unidade da linha e à integração. A ficha com ano sem mês reaparece na limpeza e na oficina, onde o estudante precisa demonstrar a trilha do valor. A passagem para o Capítulo 4 esclarece o que pode ser explorado e quais limites precisam acompanhar o resultado. |
| Rigor metodológico | Na [passagem largo–longo](../../capitulos/03-transformacao/capitulo.qmd#formato-largo-longo), a soma de 24 ocorrências sobrevive à mudança de 3 para 12 linhas. Cada combinação foi conferida na tabela de origem, pois uma troca entre células passaria pelo teste da soma. Na [junção municipal](../../capitulos/03-transformacao/capitulo.qmd#auditar-juncao-municipal), retirar Recife preserva 8 fichas e gera 1 ausência. Repetir São Paulo interrompe a junção. |
| Humanidades Digitais e ética | O [catálogo](../../capitulos/03-transformacao/capitulo.qmd#catalogo-da-transformacao) é fictício. Os códigos municipais provêm de um extrato real usado em um exercício, com ressalva para a atribuição histórica. Grafias, datas brutas e hipóteses de duplicação ficam acessíveis para refazer ou contestar uma decisão. A oficina remete às condições de acesso do Capítulo 2 para bases restritas. |
| Didática e leitura autônoma | As três camadas, as tabelas de origem e os resultados são apresentados no livro. A seção de limpeza distingue ausência, zero e inaplicabilidade. No exercício de junção, a previsão é confrontada com dois resultados técnicos diferentes. Na [oficina](../../capitulos/03-transformacao/capitulo.qmd#inventario-e-parecer), o estudante aplica o raciocínio a uma entrada própria e recebe critérios de autoavaliação. |
| Reprodutibilidade | Os Códigos 3.1 a 3.11 foram executados em ambiente novo a partir dos dados do HTML. As tabelas de saída coincidem com a execução. A data impossível é sinalizada, as duas duplicatas potenciais são mantidas e os três CSVs derivados, o intermediário e o relatório JSON são reconstruídos com os mesmos bytes das cópias distribuídas. Ambiente de teste com Python 3.10.12, pandas 2.3.3, openpyxl 3.1.5 e pypdf 5.9.0. |
| Edição acadêmica e referências | A distinção entre variável, observação e tipo de unidade está vinculada a [Wickham](https://www.jstatsoft.org/article/view/v059i10). A interpretação das variantes e da autoridade das correções se apoia em [Rawson e Muñoz](https://dhdebates.gc.cuny.edu/read/untitled-f2acf72c-a469-49d8-be35-67f9ac1e3a60/section/07154de9-4903-428e-9c61-7a92a6f22e51). A nota sobre chaves nulas e cardinalidade confere com a [documentação de junções do pandas](https://pandas.pydata.org/docs/reference/api/pandas.merge.html). |
| Edição digital e acessibilidade | Foram conferidas as 12 figuras, 13 tabelas e 11 legendas de código no HTML do Quarto 1.11.9. Os links locais, as âncoras de fichas, as remissões numeradas e os arquivos de dados foram verificados. A inspeção no Chromium detectou contraste baixo em legendas e transbordamento horizontal de tabelas em telas estreitas, tratados na folha de estilos. |
| Cobertura curricular | A matriz abaixo localiza todos os 13 itens da ementa e o produto da unidade. Os cinco notebooks contribuem com conceitos, experimentos, exercícios ou critérios da oficina. O inventário visual inclui as duas entradas sintéticas do experimento de OCR. |

## Matriz de cobertura

P indica o item do [programa](../../../notes/contexto_disciplina.md#unidade-3--como-transformar-fontes-em-dados-analisáveis). N00 a N04 indicam [guia](../../../unidade_03/00_guia_da_unidade.ipynb), [formatos](../../../unidade_03/01_formatos_importacao_e_extracao.ipynb), [limpeza](../../../unidade_03/02_estrutura_limpeza_e_qualidade.ipynb), [integração](../../../unidade_03/03_juncoes_integracao_e_reprodutibilidade.ipynb) e [oficina](../../../unidade_03/04_oficina_base_processavel.ipynb).

| Origem | Conteúdo e evidência no capítulo | Estado |
|---|---|---|
| P1, N02 §1 | [Unidade tabular](../../capitulos/03-transformacao/capitulo.qmd#preparacao-da-base). Define variável, observação e tabela por tipo de unidade. | Coberto |
| P2, N01 linha do tempo e §1 | [Formatos e importação](../../capitulos/03-transformacao/capitulo.qmd#formatos-e-importacao). Compara estrutura, marcos, leitores, separador, aba e tipo em CSV e XLSX. | Coberto |
| P2, N01 §1, N03 §2.1 | [Metadados e textos](../../capitulos/03-transformacao/capitulo.qmd#ler-metadados-e-textos). Lê objetos, atributos e texto em JSON, XML e TXT. | Coberto |
| P2–P3, N01 §3 | [Extração](../../capitulos/03-transformacao/capitulo.qmd#extracao-pdf-e-ocr). Recupera a camada textual de um PDF e explica a conferência por página. | Coberto |
| P4, N01 §4 e interpretação | [OCR](../../capitulos/03-transformacao/capitulo.qmd#ocr). Compara imagens, saídas, CER e WER e explica as consequências para busca e citação. | Coberto |
| P5, N01 §2 | [Extrato municipal](../../capitulos/03-transformacao/capitulo.qmd#extrato-municipios). Lê uma cópia versionada e explica o papel da proveniência. | Coberto |
| P6, N02 §2, N03 §2.4 | [Largo e longo](../../capitulos/03-transformacao/capitulo.qmd#formato-largo-longo). Separa tema e período e confere ocorrências por combinação. | Coberto |
| P7–P8, N00 camadas, N02 §3 | [Normalização](../../capitulos/03-transformacao/capitulo.qmd#normalizacao-e-ausencias). Mantém grafias, deriva chaves e mapeia categorias com vocabulário declarado. | Coberto |
| P8, N02 §4 | [Datas e códigos](../../capitulos/03-transformacao/capitulo.qmd#normalizacao-e-ausencias). Trata datas completas, parciais, desconhecidas e inválidas e valida o código sem perder a forma recebida. | Coberto |
| P9, N02 §5, N04 §4 | [Possíveis duplicatas](../../capitulos/03-transformacao/capitulo.qmd#possiveis-duplicatas). Identifica um par, declara os critérios e explica decisões de custódia e contagem. | Coberto |
| P10, N02 §4, N04 §4 | [Ausências](../../capitulos/03-transformacao/capitulo.qmd#normalizacao-e-ausencias). Distingue contagem zero, ausência e inaplicabilidade e registra a razão. | Coberto |
| P11, N03 §1 e A04, N04 §5 | [Junções e auditoria](../../capitulos/03-transformacao/capitulo.qmd#juncoes-e-cardinalidade). Declara cardinalidade e chave, distingue junções e testa não correspondência e expansão indevida. | Coberto |
| P12, N03 §2, N04 §5 | [Integração](../../capitulos/03-transformacao/capitulo.qmd#integracao-relacional). Liga fichas, textos e municípios e conserva temas e indicadores em tabelas com suas próprias unidades. | Coberto |
| P13, N00 camadas, N02 §6, N03 §3 | [Exportação](../../capitulos/03-transformacao/capitulo.qmd#exportacao-reprodutivel). Executa em ordem, exporta intermediário e derivados e confere esquema, chaves, vínculos e arquivos. | Coberto |
| N00 A01, N01 A02, N04 §1–2 | [Inventário](../../capitulos/03-transformacao/capitulo.qmd#inventario-e-parecer). Pede leitor, parâmetros, teste e saída. Inclui devolutiva sobre duas classes de PDF. | Coberto |
| Produto, N02 A03, N03 A04, N04 A05–A06 | [Entrega e revisão entre pares](../../capitulos/03-transformacao/capitulo.qmd#inventario-e-parecer). Exercita log, plano de integração, rubrica, reconstrução e condições para avançar à exploração. | Coberto |

## Inventário visual

| Origem | Figura no livro | Função conferida no HTML |
|---|---|---|
| N00, abertura | [3.1](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-abertura) | Preserva um caminho de volta às fontes. |
| N00, percurso | [3.2](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-percurso) | Liga as etapas à auditoria. |
| N01, linha do tempo | [3.3](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-cronologia) | Distingue marcos de desenvolvimento e documentação. |
| N01, estruturas | [3.4](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-estrutura) | Compara tabela, abas e hierarquias. |
| N01, PDF e OCR | [3.5](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-pdf) | Orienta o diagnóstico antes da extração. |
| N01, imagem limpa | [3.6](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-ocr-limpa) | Apresenta o controle de OCR. |
| N01, imagem degradada | [3.7](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-ocr-degradada) | Permite comparar a legibilidade da mesma linha. |
| N02, largo e longo | [3.8](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-largo-longo) | Acompanha uma contagem entre representações. |
| N02, transformação rastreável | [3.9](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-rastreio) | Relaciona data recebida, precisão, regra e teste. |
| N03, cardinalidades | [3.10](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-cardinalidades) | Explica como combinações multiplicam linhas. |
| N03, modelo relacional | [3.11](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-modelo) | Localiza as chaves e as unidades das tabelas. |
| N04, pacote da entrega | [3.12](../../capitulos/03-transformacao/capitulo.qmd#fig-u03-pacote) | Conecta arquivos, regras, testes e parecer. |

## Decisão

A redação integral e a cobertura curricular foram concluídas. A edição HTML está aprovada para leitura-piloto. No Chromium, a referência à tabela de produtos abriu com Enter, os links responderam a Tab e Shift+Tab e os cabeçalhos e textos alternativos apareceram na árvore de acessibilidade. Após os ajustes, não houve transbordamento horizontal a 1280, 640 ou 390 pixels, e a auditoria automatizada com axe não apontou violações no conteúdo principal nas verificações de nível A e AA aplicadas. A sessão manual com leitor de tela permanece pendente para o fechamento editorial.
