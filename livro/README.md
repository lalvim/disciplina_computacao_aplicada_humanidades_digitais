# Da pergunta à evidência

*Métodos computacionais para pesquisa em Humanidades Digitais*

O livro é a leitura de referência da disciplina. Os notebooks são os laboratórios onde o estudante pode executar o código, conferir resultados e alterar escolhas. Os capítulos 1 a 14 seguem o [conteúdo programático](../notes/contexto_disciplina.md#5-conteúdo-programático-orientado-por-problemas).

Os capítulos 0 a 15 têm redação integral. O Capítulo 0 apresenta programação e experimentos com apoio de IA. O capítulo integrador reúne oito estudos de caso, um por área, além de um laboratório complementar. A edição está em preparação para leitura-piloto.

Nos capítulos 7 e 8, o percurso vai da escolha da resposta à avaliação em casos novos. O [Capítulo 7](capitulos/07-regressao/capitulo.qmd) apresenta a formulação de uma tarefa de regressão ou classificação. O [Capítulo 8](capitulos/08-classificacao/capitulo.qmd) reúne o ajuste dos dois tipos de modelo, a separação entre treino, validação e teste e a análise dos erros. Os laboratórios da Unidade 7 que ensinam ajuste estão referenciados no Capítulo 8, junto aos da Unidade 8.

- [Prefácio dos autores](prefacio.qmd)
- [Sobre os autores](sobre-os-autores.qmd)
- [Guia de leitura com trilhas por pergunta de pesquisa](trilhas-de-leitura.qmd)
- [Guia de métodos por capítulo](guia-de-metodos.qmd)
- [Sumário clicável](sumario.qmd)
- [Índice remissivo por assunto](indice-remissivo.qmd)
- [Referências e fontes](referencias.qmd)
- [Plano de execução das aplicações por área](plano-aplicacoes.md)
- [Inventário de técnicas e métodos](inventario-de-metodos.md)
- [Plano de ampliação dos métodos](plano-ampliacao-de-metodos.md)
- [Diretrizes editoriais](diretrizes-editoriais.md)
- [Diretrizes de formatação e acessibilidade](diretrizes-formatacao.md)
- [Banca de revisão e pareceres](revisores/README.md)
- [Avaliação dos formatos e instruções de geração](formatos.md)

## Capa

A [capa em PNG](imagens/capa-da-pergunta-a-evidencia.png) foi criada com a ferramenta integrada de geração de imagens do Codex. A ilustração liga documentos de arquivo a uma matriz e a um gráfico de barras.

<details>
<summary>Instrução usada para gerar a capa</summary>

> Use case: stylized-concept. Create a finished flat front cover for a Portuguese academic book, portrait 2:3, full bleed, straight-on artwork suitable for an actual digital cover. Use a deep ink-navy field with subtle fine paper grain, generous margins, warm ivory typography and copper and muted teal accents. Set the title in an elegant, bold editorial serif across two lines in the top third, left-aligned: “Da pergunta” and “à evidência”. Below, in a restrained highly readable sans serif on two lines, typeset exactly “Métodos computacionais para” and “pesquisa em Humanidades Digitais”. In the lower middle, one original editorial illustration: pale archival leaves with understated ruling, connected by a branching thin copper graph to a small teal matrix and an illuminated circular node. Make it feel like a woodcut or fine intaglio print revised into an orderly scientific diagram, a visual progression from source to auditable evidence. Keep all details below the subtitle and above the author block. At the bottom, typeset exactly on two separate lines, in this order, in warm ivory, title case and a readable size: “Leandro Guimarães Marques Alvim” and “Ricardo Cordeiro Corrêa”. Portuguese accents must be precisely correct. Use no other text, characters, icons, imprints, labels or decorative numbering. No book mockup, no spine, no perspective, no border.

</details>

## Manuscritos dos capítulos no repositório

Os links desta seção abrem os manuscritos Quarto para edição. Para ler o livro com legendas e referências numeradas, abra `livro/_book/index.html` em um navegador. A prévia dos manuscritos no repositório ou no editor pode mostrar a sintaxe de autoria, como `@fig-u01-abertura`.

- Capítulo 0. [Programação e experimentos com inteligência artificial](capitulos/00-ia/capitulo.qmd)

1. [Da pergunta humanística ao problema computacional](capitulos/01-perguntas/capitulo.qmd)
2. [Fontes, seleção e governança dos dados](capitulos/02-fontes/capitulo.qmd)
3. [Da fonte à base processável](capitulos/03-transformacao/capitulo.qmd)
4. [Exploração quantitativa, textual e visual](capitulos/04-exploracao/capitulo.qmd)
5. [Comparações, incerteza e similaridade](capitulos/05-comparacao/capitulo.qmd)
6. [Associação, coocorrência e redes](capitulos/06-associacao/capitulo.qmd)
7. [Da pergunta ao problema de previsão](capitulos/07-regressao/capitulo.qmd)
8. [Regressão, classificação e análise dos erros](capitulos/08-classificacao/capitulo.qmd)
9. [Agrupamentos e modelagem de tópicos](capitulos/09-agrupamentos/capitulo.qmd)
10. [Entidades, relações e eventos](capitulos/10-extracao/capitulo.qmd)
11. [Séries temporais e distribuição espacial](capitulos/11-tempo-espaco/capitulo.qmd)
12. [Modelos de linguagem, recuperação e avaliação](capitulos/12-modelos-linguagem/capitulo.qmd)
13. [Validade, robustez, incerteza e vieses](capitulos/13-validade/capitulo.qmd)
14. [Reprodutibilidade, comunicação e compartilhamento](capitulos/14-comunicacao/capitulo.qmd)
15. [Aplicações em Humanidades Digitais](capitulos/15-aplicacoes/capitulo.qmd)

## Gerar a edição de leitura

Com o [Quarto](https://quarto.org/docs/get-started/) instalado, execute a partir da raiz do repositório:

```bash
quarto render livro --to html
```

Abra `livro/_book/index.html` em um navegador. Ao distribuir a edição, envie a pasta `_book` inteira para incluir imagens, estilos e arquivos de navegação. Para revisar com atualização automática, execute `quarto preview livro` e abra o endereço local informado pelo Quarto no navegador.
