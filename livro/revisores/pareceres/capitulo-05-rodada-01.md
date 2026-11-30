# Capítulo 5 · Revisão integral e matriz de cobertura

Revisão editorial interna de 29 de novembro de 2026. Programa e notebooks consultados na versão `5294b51`. A [redação integral](../../capitulos/05-comparacao/capitulo.qmd) parte da base de 24 fichas já explorada no capítulo anterior e apresenta separadamente o conjunto lexical com 12 documentos e as seis versões textuais.

- N00 · [Guia da unidade e diagnóstico](../../../unidade_05/00_guia_da_unidade.ipynb)
- N01 · [Estimativas e tamanhos de efeito](../../../unidade_05/01_estimativas_e_tamanhos_de_efeito.ipynb)
- N02 · [Variabilidade, intervalos e testes de hipótese](../../../unidade_05/02_incerteza_e_testes_de_hipotese.ipynb)
- N03 · [Representação vetorial](../../../unidade_05/03_representacao_vetorial_de_textos.ipynb)
- N04 · [Similaridade e versões](../../../unidade_05/04_similaridade_documentos_e_versoes.ipynb)
- N05 · [Oficina comparativa](../../../unidade_05/05_oficina_analise_comparativa.ipynb)

## Oito perfis

| Perfil | Evidência, ajuste e verificação |
|---|---|
| Arquitetura editorial e voz | O extremo deixado pelo Capítulo 4 dá origem ao contraste Capital menos Interior. A sensibilidade ao recorte prepara a distinção entre escolhas analíticas e variabilidade amostral. A passagem dos campos quantitativos às contagens textuais explica por que a medida agora precisa ser construída. As inversões retornam aos trechos antes da oficina e da transição para relações entre características no Capítulo 6. |
| Rigor metodológico | O contraste de médias é −203,17 palavras, com sobreposição entre grupos. D018, no Interior, tem 359 palavras e contraria a generalização de que todo documento daquele grupo é mais extenso. Sem D023, o contraste passa a −85,27. O capítulo distingue um intervalo percentil aproximado de um teste bilateral sob intercambiabilidade, uma hipótese mais forte que igualdade de médias. |
| Humanidades Digitais e crítica das fontes | A proveniência identifica os materiais simulados. Os trechos adicionais por gênero e local explicam parte da vizinhança lexical. A análise distingue extensão atribuída, frequência de forma e peso de termo. O cotejo mostra por que diferenças editoriais na transcrição somem ao retirar acentos, pontuação e palavras funcionais. |
| Didática e leitura autônoma | O leitor dispõe dos três conjuntos, da explicação de suas unidades e de tabelas que acompanham os códigos. O texto trabalha uma diferença em palavras, uma diferença em pontos percentuais, um vizinho que muda de posição e um caso de distância zero após normalização. A oficina pede uma segunda especificação e fornece exemplos de conclusão em ambos os percursos. |
| Reprodutibilidade computacional | Os oito blocos foram executados em cópia das entradas distribuídas, com Python 3.10.12, pandas 2.3.3, NumPy 2.2.6 e Matplotlib 3.10.9. As tabelas, os quatro gráficos calculados e os três CSVs de saída foram conferidos. A grafia sem acento da lista de palavras funcionais evita que `tambem` sobreviva ao filtro, com 52 termos no livro e 53 sob a regra do notebook. A diferença está explicitada. |
| Edição acadêmica e referências | O valor de p foi interpretado segundo a declaração da [American Statistical Association](https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf). A convenção suavizada de IDF foi conferida na [documentação técnica](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting) e o texto distingue o peso do uso posterior da norma no cosseno. As fórmulas têm enunciado em prosa e saída MathML no HTML. |
| Edição digital e acessibilidade | Foram conferidos legendas, remissões e textos alternativos das 16 figuras, 13 tabelas e oito listagens no Quarto 1.11.9. As figuras calculadas ganharam eixos, unidades e referências aos valores exatos. No mapa de calor, os números aparecem em cada célula. |
| Cobertura curricular e dos notebooks | A matriz localiza os sete conteúdos quantitativos, os nove textuais, as quatro questões críticas, o produto e as sete atividades. O inventário cobre os 12 arquivos visuais de origem e os quatro gráficos produzidos por código nos notebooks. |

## Matriz de cobertura

Q, T e C correspondem aos itens quantitativos, textuais e críticos do [programa da Unidade 5](../../../notes/contexto_disciplina.md#unidade-5--como-comparar-grupos-períodos-e-documentos).

| Origem | Conteúdo e evidência no capítulo | Estado |
|---|---|---|
| Q1, N01 §1–2 | [Resumos por grupo](../../capitulos/05-comparacao/capitulo.qmd#diferencas-entre-grupos). Compara médias, medianas e proporção de educação com denominadores explícitos. | Coberto |
| Q2, N01 §3 | [Diferenças](../../capitulos/05-comparacao/capitulo.qmd#tamanho-do-efeito). Contraste com sinal, referência da razão, percentual e pontos percentuais. | Coberto |
| Q3, N02 §1–2 | [Desenho e variabilidade](../../capitulos/05-comparacao/capitulo.qmd#incerteza-similaridade). Separa amostra probabilística, corpus integral, conveniência, cobertura e dependência. | Coberto |
| Q4, N02 §2–3 | [Bootstrap e intervalo](../../capitulos/05-comparacao/capitulo.qmd#bootstrap-e-intervalo). Reposição dentro do grupo, quantis, cobertura nominal e efeitos do desenho. | Coberto |
| Q5, N02 §4–5 | [Permutação e hipótese nula](../../capitulos/05-comparacao/capitulo.qmd#teste-de-permutacao). Intercambiabilidade, unidade de troca, caudas e cálculo de p com correção finita. | Coberto |
| Q6, N01 §4–5 | [Efeito padronizado](../../capitulos/05-comparacao/capitulo.qmd#tamanho-do-efeito). Desvio combinado, escala original e sensibilidade a extremo. | Coberto |
| Q7, N02 §5–6 | [Significância e relevância](../../capitulos/05-comparacao/capitulo.qmd#significancia-e-relevancia). Sentido de p, magnitude da diferença e alcance substantivo. | Coberto |
| T1–T2, N03 §1–2 | [Saco de palavras e matriz](../../capitulos/05-comparacao/capitulo.qmd#representacao-vetorial). Contagens, vocabulário, ordem perdida, normalização e consequência do filtro. | Coberto |
| T3, N03 §3 | [TF-IDF](../../capitulos/05-comparacao/capitulo.qmd#tf-idf). TF, DF, IDF suavizado, log natural, cálculo trabalhado e dependência do corpus. | Coberto |
| T4–T5, N04 §2–3 | [Jaccard e cosseno](../../capitulos/05-comparacao/capitulo.qmd#jaccard-e-cosseno). Conjuntos, direção dos vetores, repetição e validade de denominadores. | Coberto |
| T6, T9, N04 §5 | [Edição de versões](../../capitulos/05-comparacao/capitulo.qmd#distancia-de-edicao). Recorrência, inserção, exclusão, substituição, normalização por comprimento e cotejo literal. | Coberto |
| T7, N03 §4, N04 §6 | [Perfis de grupos](../../capitulos/05-comparacao/capitulo.qmd#perfis-de-grupos). Dois períodos, unidade autor ou documento, média de vetores, concatenação, gênero e ausência de autoria. | Coberto |
| T8, N04 §4–6 | [Vizinhos](../../capitulos/05-comparacao/capitulo.qmd#vizinhos-documentais). Consulta, concordância entre rankings, inversão de D004 e D005 e leitura contextual. | Coberto |
| C1–C4, N00 questões críticas | [Contraste](../../capitulos/05-comparacao/capitulo.qmd#sensibilidade-quantitativa), [interpretação](../../capitulos/05-comparacao/capitulo.qmd#significancia-e-relevancia) e [similaridade](../../capitulos/05-comparacao/capitulo.qmd#similaridade-documental). Os casos permitem distinguir sentido da medida, efeito do recorte e relevância. | Coberto |
| N00 A01, N01 A02, N02 A03 | [Diagnóstico](../../capitulos/05-comparacao/capitulo.qmd#corpus-comparacao), [quadro de estimativas](../../capitulos/05-comparacao/capitulo.qmd#estimativas-e-efeito) e [ficha inferencial](../../capitulos/05-comparacao/capitulo.qmd#significancia-e-relevancia). Pergunta, distribuição, interpretação, fontes de incerteza e limite do desenho. | Coberto |
| N03 A04, N04 A05 | [Matriz documentada](../../capitulos/05-comparacao/capitulo.qmd#matriz-documento-termo) e [relatório de pares](../../capitulos/05-comparacao/capitulo.qmd#vizinhos-documentais). Vocabulário e pesos, candidatos, discordância e retorno aos trechos. | Coberto |
| Produto, N05 A06–A07 | [Oficina](../../capitulos/05-comparacao/capitulo.qmd#oficina-comparacao). Especificações principal e alternativa, três casos, rubrica, revisão por pares, síntese e próxima pergunta. | Coberto |

## Inventário visual

| Origem | Figura | Uso |
|---|---|---|
| N00 · abertura | [5.1](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-abertura) | Apresenta os dois percursos. |
| N00 · percurso | [5.2](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-percurso) | Antecipa as etapas e o retorno. |
| N01 · diferença e relevância | [5.3](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-quantidades) | Separa três perguntas. |
| N01 · saída calculada | [5.4](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-grupos) | Compara as extensões por grupo e marca D023. |
| N02 · fluxo bootstrap | [5.5](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-bootstrap) | Mostra reposição e reestimativa. |
| N02 · saída calculada | [5.6](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-bootstrap-dados) | Representa histograma e intervalo percentil. |
| N02 · distribuição nula | [5.7](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-nula) | Introduz as caudas da referência nula. |
| N02 · saída calculada | [5.8](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-permutacao) | Mostra as diferenças simuladas e os dois limiares. |
| N02 · mapa de interpretação | [5.9](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-interpretacao) | Relaciona estimativa, intervalo, p e contexto. |
| N03 · matriz documento–termo | [5.10](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-matriz) | Liga texto, tokenização e matriz. |
| N03 · saída calculada | [5.11](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-matriz-dados) | Mostra um recorte com os valores em cada célula. |
| N03 · TF-IDF | [5.12](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-tfidf) | Distingue contagem e raridade. |
| N04 · escolha da medida | [5.13](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-medidas) | Contrasta conjunto, vetor e sequência. |
| N04 · vizinhos | [5.14](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-vizinhos) | Orienta a inspeção de rankings. |
| N04 · edição | [5.15](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-edicao) | Mostra operações de alinhamento. |
| N05 · cadeia do argumento | [5.16](../../capitulos/05-comparacao/capitulo.qmd#fig-u05-oficina) | Integra medida, casos e argumento. |

## Decisão

Redação integral e cobertura curricular concluídas. Edição HTML aprovada para leitura-piloto. As expressões de efeito padronizado, TF-IDF e similaridade foram distribuídas em blocos menores para a tela estreita. No Chromium, conferiram-se navegação por teclado, árvore de acessibilidade e fórmulas com a rede bloqueada. A auditoria com axe não encontrou violações nas verificações automatizadas aplicadas ao conteúdo principal. A sessão manual com leitor de tela permanece pendente para o fechamento editorial.
