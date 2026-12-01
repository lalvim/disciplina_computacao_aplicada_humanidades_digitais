# Plano de ampliação dos métodos

O [inventário](inventario-de-metodos.md) registra a cobertura dos 15 capítulos. O [guia de métodos](guia-de-metodos.qmd) já indica os métodos disponíveis e os previstos. Este plano organiza a ampliação a partir de perguntas que o livro ajudará o leitor a responder. Cada ampliação aproveita uma seção existente e retoma uma trilha ou um caso quando isso ajuda a entender o valor da técnica.

## Primeira etapa · concluída

A análise temática está desenvolvida no [Capítulo 9](capitulos/09-agrupamentos/capitulo.qmd#analise-tematica-entrevistas) e no [caso de Ciências Sociais](capitulos/15-aplicacoes/capitulo.qmd#ciencias-sociais-entrevistas). O percurso de Educação liga [sorteio e pesos](capitulos/02-fontes/capitulo.qmd#amostragem-escolas) a [cenários e imputação](capitulos/05-comparacao/capitulo.qmd#imputacao-item) e à [estimativa ponderada](capitulos/15-aplicacoes/capitulo.qmd#educacao-sorteio). A avaliação aparece na [validação por moldes](capitulos/08-classificacao/capitulo.qmd#validacao-agrupada) e na [previsão em origens sucessivas](capitulos/15-aplicacoes/capitulo.qmd#economia-origens-sucessivas). O [notebook complementar](capitulos/15-aplicacoes/laboratorio.ipynb) reúne as implementações.

### 1. Análise temática de entrevistas

- **Introduzir no [Capítulo 1](capitulos/01-perguntas/capitulo.qmd#pergunta-operacionalizacao).** Depois das duas regras aplicadas aos jornais, incluir um exemplo curto de unidade de codificação em um excerto de entrevista, com livro de códigos e registro da decisão.
- **Desenvolver no [Capítulo 9](capitulos/09-agrupamentos/capitulo.qmd#agrupamento-textual).** Depois do agrupamento textual, mostrar a passagem de trechos a códigos e de códigos a temas. Incluir critérios de aplicação, distinção entre categorias definidas antes e durante a leitura, memos, revisão do livro de códigos e um relato que desafie uma interpretação. Relacionar agrupamentos à exploração inicial do corpus.
- **Aplicar no [Capítulo 15](capitulos/15-aplicacoes/capitulo.qmd#aplicacao-ciencias-sociais).** Estender a trilha sobre barreiras à participação em reuniões com entrevistas didáticas, excertos verificáveis e cuidados de acesso. O estudante deve conseguir reconstruir um tema e explicar por que a frequência de menções descreve o corpus reunido.

### 2. Amostragem, não resposta e imputação

- **Desenvolver no [Capítulo 2](capitulos/02-fontes/capitulo.qmd#vieses-e-silencios).** Inserir o desenho de um questionário entre cobertura e metadados. Delimitar a população e a lista de recrutamento, comparar seleção aleatória simples e estratificada e registrar convites, respostas e taxa de resposta por grupo. Introduzir pesos quando o desenho ou o ajuste de não resposta os justificar. Explicar o alcance de cada tipo de peso.
- **Estimar no [Capítulo 5](capitulos/05-comparacao/capitulo.qmd#incerteza-similaridade).** Retomar o questionário antes do bloco de reamostragem. Comparar análise de casos completos, cenários de não resposta e um exemplo de imputação sob hipóteses declaradas. Proceder separadamente com ausência de resposta ao item e falta de pessoas ou unidades no levantamento. Explicitar a incerteza devida aos valores imputados.
- **Aplicar no [Capítulo 15](capitulos/15-aplicacoes/capitulo.qmd#aplicacao-educacao).** Ampliar o caso de bibliotecas escolares para que a população, o sorteio, a não resposta e os denominadores possam ser conferidos. Mostrar um cenário em que a ponderação muda a estimativa e indicar o que ela depende de conhecer sobre os grupos.

### 3. Validação agrupada, desempenho e previsão temporal

- **Executar no [Capítulo 8](capitulos/08-classificacao/capitulo.qmd#classificacao-avaliacao).** Partir dos moldes textuais compartilhados entre partições. Usar um identificador de documento, jornal ou processo, manter todos os trechos correspondentes no mesmo grupo e comparar validação aleatória e validação cruzada agrupada. Aprender a transformação somente no treino de cada partição. Reservar um teste final que represente o uso.
- **Completar a avaliação no [Capítulo 8](capitulos/08-classificacao/capitulo.qmd#da-probabilidade-a-classificacao) e retomá-la no [Capítulo 13](capitulos/13-validade/capitulo.qmd#vieses-e-transporte).** Incluir curva precisão–revocação e comparação de calibração em predições fora do ajuste. Mostrar que a escolha de um limiar e a interpretação de diferenças por grupo dependem do tipo de caso reservado.
- **Aplicar no [Capítulo 15](capitulos/15-aplicacoes/capitulo.qmd#aplicacao-economia).** Ampliar a previsão de admissões com origens sucessivas. Fixar o horizonte, usar apenas dados disponíveis em cada origem e calcular, nas mesmas datas, os erros da regressão e da regra sazonal simples. Retomar a lógica na discussão temporal do [Capítulo 11](capitulos/11-tempo-espaco/capitulo.qmd#tendencia-e-ruptura).

## Segunda etapa

As três ampliações a seguir desenvolvem trilhas em que a técnica adicional muda o que o estudante consegue observar ou avaliar.

| Ampliação | Ponto de inserção | O que o exemplo deve permitir conferir |
|---|---|---|
| **4. Regressão para contagens e dados agrupados** | No [Capítulo 8](capitulos/08-classificacao/capitulo.qmd#diagnostico-linear), depois do diagnóstico da regressão linear e antes da classificação. | Comparar Poisson e binomial negativa para contagens, explicitar a exposição em uma comparação de taxas e examinar sobredispersão. Depois, apresentar um intercepto por grupo num modelo multinível com instituições, escolas ou jornais. Escolher a partição de avaliação conforme o uso em grupos conhecidos ou novos. |
| **5. Vizinhança espacial e decomposição sazonal** | No [Capítulo 11](capitulos/11-tempo-espaco/capitulo.qmd#escala-territorial), após os efeitos de escala e agregação. No trecho sobre [tendência e ruptura](capitulos/11-tempo-espaco/capitulo.qmd#tendencia-e-ruptura), ampliar a leitura temporal. | Ligar uma malha real por chaves verificadas, documentar unidade, sistema de coordenadas e vizinhança, e comparar o Moran global com duas especificações. A extensão local examina agrupamentos com suas limitações inferenciais. A parte temporal mostra decomposição sazonal com uma série mensal longa o suficiente e compara o que ela acrescenta à leitura de médias móveis. |
| **6. Recuperação generativa e reconhecimento de entidades por modelo** | No [Capítulo 12](capitulos/12-modelos-linguagem/capitulo.qmd#recuperacao-aumentada), após a referência extrativa. No [Capítulo 10](capitulos/10-extracao/capitulo.qmd#avaliacao-da-extracao), após a auditoria das regras de reconhecimento. | Executar um RAG pequeno com segmentação, busca lexical e vetorial, geração e auditoria de citações. Comparar as respostas com a referência extrativa usando a mesma rubrica, inclusive perguntas sem evidência. Para entidades, comparar regras e modelo treinado nos mesmos trechos de teste e examinar os erros de fronteira e tipo. Registrar versões, entradas e saídas. |

## Terceira etapa

Estas ampliações podem entrar como seções de consulta, aplicações específicas ou material de laboratório, conforme a pergunta que justificou sua inclusão.

| Ampliação | Ponto de inserção | O que o exemplo deve permitir conferir |
|---|---|---|
| **7. Aquisição de fontes, SQL e marcação textual** | No [Capítulo 2](capitulos/02-fontes/capitulo.qmd#metadados-e-proveniencia), consulta por API. No [Capítulo 3](capitulos/03-transformacao/capitulo.qmd#juncoes-e-cardinalidade), integração da resposta de API, junção em SQL e introdução à marcação TEI ao tratar os formatos. Na [aplicação de Letras](capitulos/15-aplicacoes/capitulo.qmd#aplicacao-letras), cotejo com TEI. | Preservar uma resposta de API e sua consulta, demonstrar paginação, recuperar em SQL uma junção já feita com tabelas e ligar uma variante marcada em TEI à versão de origem. Usar uma cópia com condições de reuso documentadas para a execução local. |
| **8. Procedimentos inferenciais usuais** | No [Capítulo 5](capitulos/05-comparacao/capitulo.qmd#significancia-e-relevancia), após bootstrap e permutação. Remeter ao [Capítulo 6](capitulos/06-associacao/capitulo.qmd#contingencia-e-cramer) para tabelas pequenas. | Escolher entre teste t de Welch para grupos independentes, comparação pareada e teste exato de Fisher em tabela pequena. Trabalhar tamanho de efeito, intervalo, condições do desenho e correção de multiplicidade em uma família definida de comparações. |
| **9. Desenho causal** | No [Capítulo 13](capitulos/13-validade/capitulo.qmd#tipos-de-validade), em uma extensão após validade interna. | Distinguir uma associação de uma pergunta de efeito. Desenvolver um caso simples de diferenças em diferenças com dois grupos, períodos pré e pós, inspeção de trajetórias anteriores e explicitação das hipóteses e ameaças. |
| **10. Representações textuais e projeções** | No [Capítulo 4](capitulos/04-exploracao/capitulo.qmd#concordancias), lematização. No [Capítulo 9](capitulos/09-agrupamentos/capitulo.qmd#topicos-vetoriais), tópicos por embeddings. | Comparar formas originais e lemas com leitura de concordâncias. Comparar LDA e uma abordagem baseada em embeddings no mesmo corpus e ler os casos que trocam de tópico. Se a projeção fizer parte da pergunta, incluir PCA ou UMAP com explicação das propriedades que a figura preserva. |

## Critérios de entrega por ampliação

1. Explicitar a pergunta, a unidade de análise, os dados necessários e o limite da conclusão. Ligar a seção à passagem que motivou a ampliação e inserir o novo exemplo sem interromper o argumento do capítulo.
2. Incluir no livro a fonte, os elementos necessários para entender o exemplo e pelo menos uma saída interpretada. Nos casos qualitativos, isso inclui os excertos, a decisão de codificação e seu vínculo com o argumento. Nos exemplos computacionais, numerar e referenciar código, tabela e figura, com legendas e links para os dados.
3. Preparar a prática no notebook e executá-la de início ao fim. Conferir as saídas, a origem dos dados e os casos de borda. Escolher se o laboratório entra na unidade correspondente ou no laboratório de aplicações do Capítulo 15.
4. Aplicar a revisão de rigor, didática, encadeamento, fontes, reprodutibilidade, acessibilidade e cobertura. Conferir a edição HTML e trocar a indicação **Em planejamento** no guia quando a seção e sua aplicação estiverem disponíveis para leitura.
