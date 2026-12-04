# Diretrizes editoriais do livro didático

O livro deve permitir que um estudante de pós-graduação em Humanidades reconstrua uma análise sem depender de uma aula prévia de programação. O texto deve manter rigor suficiente para que outro pesquisador possa discutir a escolha do método, auditar a evidência e identificar o alcance da conclusão.

## Escopo e relação com os notebooks

O [Capítulo 0](capitulos/00-ia/capitulo.qmd) ensina procedimentos de programação e experimentação com apoio de IA que podem ser retomados ao longo do livro. Os capítulos 1 a 14 correspondem às unidades do [conteúdo programático](../notes/contexto_disciplina.md#5-conteúdo-programático-orientado-por-problemas). O [capítulo integrador](capitulos/15-aplicacoes/capitulo.qmd) reúne aplicações que combinam decisões ensinadas em diferentes unidades. O livro deve cobrir integralmente **todos os itens do conteúdo programático de `notes/contexto_disciplina.md` e todos os conteúdos didáticos dos notebooks das unidades**. Isso inclui assuntos que aparecem apenas nos notebooks, como conceitos, distinções, procedimentos, exemplos, interpretações de saídas, limitações e aprendizagens trabalhadas nas atividades.

**O livro deve ser autônomo em conteúdo.** Quem lê apenas o capítulo deve poder entender os conceitos, conhecer as fontes e os dados usados, acompanhar as decisões metodológicas e interpretar os resultados apresentados. Os notebooks complementam a leitura com a parte experimental: executar o código, reproduzir resultados, alterar condições e explorar novos casos. Apresente no livro a informação necessária para entender o experimento e o que ele demonstra.

Um assunto está coberto quando o livro o ensina com a profundidade necessária para que o leitor o compreenda e saiba aplicá-lo ou interpretá-lo. Menções, listas de tópicos e links para notebooks contam como remissões. O capítulo pode integrar exemplos, reorganizar a exposição e remeter a uma seção de outro capítulo que desenvolva o assunto. A matriz deve indicar onde esse ensino ocorre.

O plano da unidade determina a pergunta, os conceitos e o produto cumulativo. Ao transpor um experimento, reconstrua o argumento em prosa e confira a versão da fonte, a unidade de análise, os parâmetros e os números da saída. Use o notebook como complemento executável. Para atividades de laboratório e de oficina, apresente no livro o raciocínio que o leitor deverá aplicar e a interpretação esperada.

Ao apresentar código, diga o que ele permite verificar, remeta à sua legenda numerada e mostre o resultado de uma execução com os dados do exemplo. Escolha a forma de saída que ajude o leitor a interpretar o resultado sem precisar executar o notebook. Quando houver código de preparação, mostre a transformação que ele produziu ou a saída em que ela será usada. Siga as [diretrizes de formatação do código](diretrizes-formatacao.md#tipografia-linguagem-e-código).

Um capítulo desenvolvido deve expandir o que o notebook concentra. Explique a construção da medida, mostre de onde vem a evidência, compare métodos plausíveis e desenvolva pelo menos um caso em que a decisão inicial produziria uma leitura inadequada. A extensão acompanha a complexidade do argumento. Use exemplos trabalhados e transições que explicitem dependências em vez de preencher um número de páginas.

### Apresentação de cada corpus ou conjunto de dados

Antes do primeiro filtro, cálculo ou interpretação, apresente no próprio capítulo **todo corpus, catálogo ou conjunto de dados novo**, inclusive os fictícios e os recortes que mudam a unidade ou o alcance da análise. Coloque a apresentação junto ao primeiro exemplo que usa os dados. Se o capítulo retomar um conjunto já apresentado, indique onde ele foi descrito e explique o que mudou neste uso.

- Diga para que os dados foram reunidos, de onde vieram, quem os produziu ou mantém e se são reais, fictícios, anonimizados ou simulados. Quando houver fontes externas, identifique o acervo ou repositório, a versão consultada e os créditos e condições de acesso e reuso pertinentes.
- Informe a unidade de análise e o que cada linha, documento ou observação representa. Descreva tamanho, composição, recorte e critérios de inclusão quando aplicáveis. Distinga a fonte, o catálogo, os arquivos consultáveis e o corpus efetivamente analisado.
- Apresente os campos, categorias ou anotações necessários para acompanhar a análise. Mostre um registro, trecho ou pequena tabela e explique como o leitor deve interpretá-lo. Deixe claro quais valores vieram da fonte, quais foram atribuídos pela pesquisa e o que uma ausência significa.
- Explicite o que o conjunto permite observar e o principal limite da evidência. Identifique os arquivos e as instruções de uso quando fizer sentido encaminhar o leitor ao experimento.

Na revisão, leia o primeiro exemplo com o notebook fechado. Confira se é possível identificar o conjunto usado, entender o que entra na análise e explicar o resultado a partir da apresentação no livro.

### Acesso a arquivos e registros citados

Vincule cada arquivo mencionado ao arquivo ou à sua página de consulta. Se o caminho aparecer em um bloco de código, mantenha o código copiável e coloque o link no texto que introduz ou explica o exemplo. Para dados distribuídos com a edição, confira se o arquivo corresponde à versão analisada e acompanha o HTML.

Quando o texto citar um item pelo identificador, dê ao leitor um caminho direto até o registro. Use a linha da tabela do capítulo se ela já mostrar o dado necessário. Inclua a linha quando ela for essencial para acompanhar o exemplo. Se a tabela principal for uma amostra curta, vincule o identificador à linha de uma tabela de conferência ou ao local exato no arquivo de origem. Identificadores reutilizados devem levar ao conjunto correto.

Quando a fonte for restrita, vincule a ficha pública ou a página do acervo, se disponível, e indique o que pode ser consultado. Um registro fictício deve levar à ficha simulada ou ao conjunto do exercício.

## Arquitetura de um capítulo

1. **Problema orientador.** Abra com uma questão das Humanidades e mostre o que está em jogo. Retome, em um parágrafo, o que o capítulo anterior tornou possível.
2. **Conceitos e pressupostos.** Defina os termos antes de usá-los. Dê um exemplo positivo, um caso-limite e uma alternativa metodológica quando houver mais de uma solução defensável.
3. **Exemplo trabalhado.** Mostre documento ou dados, unidade de observação, decisão de representação, operação e resultado. Refaça à mão uma parte pequena quando isso ajudar a leitura.
4. **Interpretação.** Leia números, linhas ou elementos da figura com o estudante. Declare pressupostos, unidade, denominador, incerteza e o alcance da afirmação.
5. **Laboratório e transferência.** Indique o notebook e a seção exata. Proponha uma alteração com consequência observável. Depois, peça ao estudante que aplique o raciocínio ao seu corpus.
6. **Síntese, prática e continuidade.** Retome o resultado e o limite, proponha exercícios com feedback comentado e faça o próximo capítulo nascer de uma pergunta que ainda resta.

Toda seção e subseção deve fazer uma ponte com o trecho anterior. Retome uma decisão, uma pergunta, um resultado ou um caso e mostre como ele motiva o passo seguinte. A ponte pode estar no fecho anterior ou na abertura seguinte. Ao passar para exercícios, laboratórios ou leituras, indique o que o leitor poderá testar, aplicar ou aprofundar. A [revisão de arquitetura editorial](revisores/01-arquitetura-editorial.md#continuidade-entre-seções-e-subseções) verifica essas passagens em sequência.

A frase de transição precisa se ligar também à frase que vem depois dela. Se a transição anuncia uma escolha, explicite o critério antes de apresentar a primeira categoria. Leia em sequência o fecho anterior, a ponte e o início da explicação para conferir se o leitor consegue acompanhar o raciocínio frase a frase.

No Capítulo 1, a expressão “tipo de resposta” prepara a distinção entre finalidades de pesquisa. A abertura pode explicitar essa relação antes de definir a primeira finalidade.

> Para decidir o que observar na fonte que você anotou, comece pelo tipo de resposta que espera obter. Para isso, vamos distinguir três finalidades de pesquisa.
>
> Uma pergunta **descritiva** procura caracterizar o material estudado.

## Voz autoral e conversa com o leitor

Escreva como quem examina uma fonte com o leitor à mesa. A personalidade do livro aparece na escolha do detalhe que merece atenção, na pergunta que esse detalhe provoca e na maneira de pensar a resposta em voz alta. Mantenha esse tom ao longo do capítulo, desde a abertura até a leitura do resultado e a devolutiva dos exercícios.

- **Comece com algo que o leitor possa inspecionar.** Um trecho, um número, uma imagem ou uma decisão concreta pode tornar uma definição necessária. Apresente o termo técnico quando ele der nome à diferença que o leitor acabou de observar.
- **Convide o leitor a perceber e a testar.** Use “repare”, “veja que interessante” ou uma pergunta curta quando houver um detalhe específico ao qual apontar. Use “podemos” quando autor e leitor tiverem um próximo passo em comum. Reserve “você” para uma decisão ou observação que o leitor possa fazer. Varie a construção conforme a passagem e releia em voz alta para perceber convites repetidos ou mecânicos.
- **Dê espaço à curiosidade.** Quando valer a pena prever o que vai acontecer, formule a pergunta antes de mostrar o resultado. Na devolutiva, explique por que o resultado saiu daquele jeito e o que ele permite afirmar. Diga que evidência ainda falta quando a conclusão depender dela.
- **Mantenha a precisão na conversa.** Nomeie a fonte, a categoria, o recorte ou o denominador que sustenta a observação. Descreva pessoas, documentos e situações sensíveis com o vocabulário e o contexto que o caso pede. Preserve a passagem entre as frases mesmo quando muda o ritmo da prosa.

No Capítulo 2, a contagem do público leitor cria uma surpresa que o leitor pode verificar na tabela.

> Veja que interessante. O público leitor aparece em quatro registros tanto no catálogo da janela quanto na lista de itens públicos. Mesmo assim, sua participação sobe de 4 em 12 para 4 em 7. O que mudou? Outros registros saíram da lista. Podemos voltar à tabela e acompanhar quem ficou de fora em cada etapa.

### Referências de escrita didática

Use estas passagens para estudar escolhas de escrita e adaptá-las aos casos e ao vocabulário do livro.

- **Allen B. Downey, *Think Stats*.** No exercício sobre o tempo entre gols, apresenta dois estimadores plausíveis e convida o leitor a testar o que cada um entrega. Use esse tipo de convite quando já houver uma alternativa concreta a comparar. [Capítulo sobre estimação](https://allendowney.github.io/ThinkStats/chap08.html#exercises)
- **Marc Bloch, *Apologia da história*.** Abre um livro de metodologia com a pergunta de um filho sobre para que serve a história. Procure uma pergunta concreta que possa sustentar a discussão metodológica. [Edição brasileira da Zahar](https://www.companhiadasletras.com.br/9788571106093-apologia-da-historia/p)
- **Hadley Wickham, Mine Çetinkaya-Rundel e Garrett Grolemund, *R for Data Science*.** Mostram um gráfico que já tem eixos e ainda carece de pontos. O que falta na figura dá sentido à próxima operação. [Capítulo sobre visualização](https://r4ds.hadley.nz/data-visualize)
- **William J. Turkel e Adam Crymble, *Programming Historian*, em tradução de Felipe Lamarca.** Explicam em linguagem corrente o que pretendem contar numa transcrição de julgamento e discutem a aproximação antes de seguir com a análise. [Lição sobre normalização de dados textuais](https://programminghistorian.org/pt/licoes/normalizacao-dados-textuais-python)

## Casos, exercícios e evidência

Use um caso condutor quando ele ajudar a transferir decisões entre capítulos. Inclua casos de contraste que cubram outras áreas das Humanidades, gêneros documentais e contextos brasileiros ou latino-americanos quando houver fontes pertinentes. Identifique no texto e nas legendas se os dados são reais, fictícios, anonimizados ou simulados. Para dados reais, documente proveniência, acesso, licença e transformações. Para os fictícios, explicite o que eles permitem demonstrar.

As atividades devem passar de interpretação guiada a decisão autônoma. Em questões objetivas, use alternativas plausíveis ligadas a erros típicos e explique a resposta. Em questões abertas, ofereça uma resposta comentada e critérios para outras respostas defensáveis. Preserve a contribuição de cada capítulo ao relatório-notebook cumulativo.

### Ilustrações dos notebooks

Antes de redigir ou revisar o capítulo, percorra todos os notebooks da unidade, do guia à oficina. Inventarie as ilustrações, diagramas, fac-símiles e gráficos apresentados nas células e nas saídas. Localize cada figura no livro ou incorpore uma versão equivalente que preserve o que ela ensina. Se a mesma figura aparecer em mais de um notebook, uma ocorrência no capítulo com as remissões pertinentes é suficiente. Registre no parecer qualquer adaptação ou decisão de omissão, com sua justificativa.

Introduza a figura na passagem em que ela ajuda a responder uma pergunta ou a observar um detalhe. Diga o que olhar e retome na prosa o que a imagem mostra. Em um gráfico, confira os dados, a unidade, o recorte e o denominador, sobretudo se o exemplo do livro usa outra seleção. Escreva legenda e texto alternativo e preserve a origem, o crédito e as condições de reuso. Siga as [diretrizes de formatação e acessibilidade](diretrizes-formatacao.md).

Ao apresentar uma figura ou tabela, indique seu número na frase que orienta a leitura. Escreva, por exemplo, “Na Figura 1.2, compare a primeira linha com a coluna da direita”. A legenda numerada fica abaixo do elemento e fora dele. Confira a referência e a posição da legenda na edição renderizada.

### Intuição visual antes do algoritmo

Antes de descrever os passos de um algoritmo em prosa, fórmula, pseudocódigo ou código, apresente uma ilustração com um exemplo pequeno. Introduza a figura com a pergunta que motiva a operação. Mostre a entrada, o que muda e a saída. Quando uma repetição ajudar a compreender o método, mostre duas iterações ou estados consecutivos. Para um algoritmo com decisões, acompanhe casos pelas alternativas relevantes.

Logo após a legenda, explique o exemplo em prosa. Retome os mesmos casos, rótulos, valores e unidades, acompanhe as operações na ordem do desenho e diga por que o resultado muda. A partir dessa leitura, introduza o procedimento geral e o código. Identifique os exemplos construídos para ensinar a operação e confira se as figuras reaproveitadas dos slides correspondem aos dados e às regras do livro. Preserve também uma figura de resultado quando ela responder a uma pergunta diferente da ilustração do procedimento.

## Referências e revisão

Use fontes primárias para dados, definições normativas e resultados de pesquisa. Relacione a literatura à decisão que ela fundamenta. Confira autoria, título, ano, veículo e identificador. Em citações diretas, indique a página ou localização. Use um estilo bibliográfico único na edição e documente a escolha antes de diagramar. O [levantamento por unidade](referencias.qmd) serve de ponto de partida.

Antes de fechar um capítulo, aplique os [perfis e o protocolo de revisão do livro](revisores/README.md). Confronte exemplos e afirmações com as saídas executadas. Peça a alguém que leia o capítulo sem explicação oral e reconstrua a passagem da pergunta ao resultado. Registre os pontos onde a leitura parou, a causa e a correção feita. Use os [critérios de revisão da disciplina](../notes/revisores/README.md) para conferir os materiais de laboratório.

O [revisor de cobertura curricular e dos notebooks](revisores/08-cobertura-curricular-e-notebooks.md) mantém uma [matriz de cobertura](revisores/modelo-de-matriz-de-cobertura.md) para cada capítulo. O fechamento editorial exige que cada item inventariado esteja coberto e tenha uma seção do livro indicada como evidência. Revise a matriz quando o conteúdo programático ou os notebooks mudarem.
