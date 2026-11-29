# Livro de computação aplicada a problemas em Humanidades Digitais

O livro é a leitura de referência da disciplina. Os notebooks são os laboratórios onde o estudante pode executar o código, conferir resultados e alterar escolhas. Os 14 capítulos seguem o [conteúdo programático](../notes/contexto_disciplina.md#5-conteúdo-programático-orientado-por-problemas).

Os capítulos 1 e 2 têm redação integral, com exercícios comentados e percurso de laboratório. Os demais capítulos estão em elaboração. Cada um já tem um caso inicial, um plano de desenvolvimento e as ligações com a unidade correspondente.

- [Sumário clicável](sumario.qmd)
- [Índice remissivo por assunto](indice-remissivo.qmd)
- [Referências e fontes](referencias.qmd)
- [Diretrizes editoriais](diretrizes-editoriais.md)
- [Diretrizes de formatação e acessibilidade](diretrizes-formatacao.md)
- [Banca de revisão e pareceres](revisores/README.md)
- [Avaliação dos formatos e instruções de geração](formatos.md)

## Manuscritos dos capítulos no repositório

Os arquivos `.qmd` são os manuscritos Quarto. A edição HTML gerada abaixo apresenta as legendas e as referências numeradas e clicáveis. A sintaxe de autoria, como `@fig-u01-abertura`, aparece na visualização direta do manuscrito.

1. [Da pergunta humanística ao problema computacional](capitulos/01-perguntas/capitulo.qmd)
2. [Fontes, seleção e governança dos dados](capitulos/02-fontes/capitulo.qmd)
3. [Da fonte à base processável](capitulos/03-transformacao/capitulo.qmd)
4. [Exploração quantitativa, textual e visual](capitulos/04-exploracao/capitulo.qmd)
5. [Comparações, incerteza e similaridade](capitulos/05-comparacao/capitulo.qmd)
6. [Associação, coocorrência e redes](capitulos/06-associacao/capitulo.qmd)
7. [Regressão linear e logística](capitulos/07-regressao/capitulo.qmd)
8. [Classificação supervisionada e análise dos erros](capitulos/08-classificacao/capitulo.qmd)
9. [Agrupamentos e modelagem de tópicos](capitulos/09-agrupamentos/capitulo.qmd)
10. [Entidades, relações e eventos](capitulos/10-extracao/capitulo.qmd)
11. [Séries temporais e distribuição espacial](capitulos/11-tempo-espaco/capitulo.qmd)
12. [Modelos de linguagem, recuperação e avaliação](capitulos/12-modelos-linguagem/capitulo.qmd)
13. [Validade, robustez, incerteza e vieses](capitulos/13-validade/capitulo.qmd)
14. [Reprodutibilidade, comunicação e compartilhamento](capitulos/14-comunicacao/capitulo.qmd)

## Gerar a edição de leitura

Com o [Quarto](https://quarto.org/docs/get-started/) instalado, execute a partir da raiz do repositório:

```bash
quarto render livro --to html
```

Abra `livro/_book/index.html`. Para revisar com atualização automática, use `quarto preview livro`.
