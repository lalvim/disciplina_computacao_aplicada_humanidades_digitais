# Diretrizes de formatação e acessibilidade

A edição principal é lida em navegador. A hierarquia das seções, as legendas e as remissões devem continuar úteis na edição impressa e em tecnologias assistivas.

## Estrutura e navegação

- Use um título de nível 1 por capítulo, nível 2 para seções e nível 3 para subseções. Use títulos específicos, pesquisáveis e consistentes com o sumário.
- Na abertura dos capítulos numerados, use a numeração gerada pelo livro em uma linha própria e apresente o título temático em destaque logo abaixo. Em seguida, coloque a pergunta orientadora em itálico, na classe `.pergunta-orientadora`, antes do primeiro parágrafo. Nos capítulos das unidades, formule-a a partir do problema do conteúdo programático. No capítulo integrador, use uma pergunta que ligue as aplicações. O primeiro parágrafo deve levar a pergunta a um caso concreto. No sumário, apresente a mesma pergunta em itálico abaixo do título clicável. Use os títulos temáticos na navegação lateral.
- O Capítulo 0 tem rótulo editorial na abertura e fica fora do contador de capítulos do Quarto, que começa no Capítulo 1. Nas tabelas e nos códigos do Capítulo 0, mantenha os números com prefixo `0.` nas legendas e use links para IDs locais nas chamadas.
- Cadastre capítulos e partes em `_quarto.yml`. Atualize o sumário e o índice remissivo na mesma revisão em que mudar uma seção.
- Atribua identificadores estáveis e em minúsculas às seções remissivas, com palavras separadas por hífen. Use referências cruzadas para figuras, tabelas e equações numeradas. Confira os links no HTML gerado.
- Use textos de link descritivos e inclua o nome da seção ou do notebook. Para uma edição fechada, fixe os links de laboratório na tag ou revisão correspondente.

## Tipografia, linguagem e código

- Escreva em português brasileiro. Defina primeiro o termo em português e inclua o equivalente em inglês quando isso ajudar a consultar a literatura.
- Use parágrafos com uma ideia desenvolvida, itálico para termos introduzidos ou títulos de obras e negrito com parcimônia. Reserve listas para sequências ou conjuntos de itens.
- Em prosa e tabelas, mantenha notação brasileira para números e explicite a unidade. No código, preserve a sintaxe da linguagem. Introduza os símbolos das fórmulas, explique a leitura e trabalhe um valor de exemplo.
- Use blocos de código com linguagem identificada. Mostre os trechos necessários para explicar a operação e vincule o notebook para a execução completa. Escreva a interpretação do resultado também em texto.
- Dê a cada bloco de código didático um identificador `lst-` e uma legenda numerada e breve, como **Código 1.1:** seguida da operação demonstrada. Mencione o bloco pelo número no texto, usando a referência cruzada do Quarto, e confira a legenda e o link após renderizar.
- Mostre o resultado observado na execução em uma tabela, figura ou saída textual legível. Identifique a que código ele corresponde. Se exibir somente parte do resultado, declare o recorte. Use uma tabela ou figura já existente quando ela mostrar a saída do código.

## Imagens, tabelas e acesso

- Dê às figuras legenda, texto alternativo e fonte, quando pertinente. Descreva no corpo o padrão que sustenta a interpretação. Em gráficos, inclua unidade, escala, tamanho da amostra quando relevante e marcadores além da cor.
- Em diagramas, use setas em série quando houver ordem temporal ou dependência entre as operações. Mostre alternativas em ramos, entradas simultâneas convergindo para a mesma operação e campos do mesmo registro lado a lado. Em grafos dirigidos, explicite na legenda o significado da direção de cada aresta. Confira se a imagem, a legenda, o texto alternativo e a passagem que a cita descrevem a mesma relação.
- Faça as tabelas em texto, com cabeçalhos de coluna inequívocos. Use uma tabela de apoio quando valores exatos forem essenciais para interpretar um gráfico. Evite fotografias de tabelas ou de código.
- Coloque a legenda fora da imagem ou da grade de dados, imediatamente abaixo da figura ou da tabela. Use os rótulos numerados por capítulo, como **Figura 1.1:** ou **Tabela 2.1:**. O título incorporado à imagem pode complementar a legenda editorial.
- Mencione cada figura e tabela pelo número no corpo do texto, de preferência antes do elemento. Use referências cruzadas do Quarto, com identificadores `fig-` e `tbl-` e chamadas como `@fig-exemplo` e `@tbl-exemplo`. Ao retomar um elemento, use o número sempre que o leitor precisar localizá-lo. Confira na edição renderizada se as chamadas aparecem como texto numerado e se os links levam ao elemento correto.
- Use contraste suficiente, conteúdo legível com ampliação e navegação por teclado. Adote a hierarquia dos títulos no arquivo de origem. Confira links, ordem de leitura, zoom, casos de rolagem horizontal e ao menos um percurso com leitor de tela em cada edição.
- Na prova em PDF, revise quebras de página, tamanho de figuras e remissões. Preserve a legibilidade em tons de cinza e verifique se cada tabela continua próxima à explicação.

## Elementos da edição

A abertura reúne título, subtítulo, apresentação, instruções de leitura e sumário. Ao final ficam referências e fontes, seguidas do índice remissivo. Antes de publicar uma edição, complete folha de rosto e créditos com autoria, versão ou edição, data, licença e declaração de fontes ou materiais de terceiros.

O sumário segue a ordem dos capítulos. O índice remissivo segue a ordem alfabética dos conceitos e aponta para a seção que desenvolve cada termo. Use remissões do tipo “ver também” para relações que ajudem o leitor a navegar.
