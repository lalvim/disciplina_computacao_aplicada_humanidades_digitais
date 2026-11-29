# Formatos de autoria e publicação

O formato de autoria é **Quarto Markdown (`.qmd`)**. A edição principal é **HTML multipágina**. O livro usa prosa contínua, seções numeradas, referências cruzadas, sumário lateral, busca e navegação entre capítulos. Cada unidade corresponde a um arquivo em sua própria pasta. [Documentação de livros Quarto](https://quarto.org/docs/books/) · [Estrutura de um livro](https://quarto.org/docs/books/book-structure.html)

| Formato | Papel na edição |
|---|---|
| Quarto Markdown | Fonte versionável para editar capítulos em Git, manter referências cruzadas e gerar as edições. |
| HTML | Leitura principal em navegador, com busca, sumário clicável e acesso aos laboratórios. Distribua a pasta gerada inteira, incluindo os recursos. |
| PDF | Edição complementar para impressão, paginação e leitura linear. Requer uma instalação compatível de LaTeX e revisão de quebras, figuras e tabelas. |
| EPUB | Possível edição complementar para leitores digitais. Antes de oferecer, teste fórmulas, tabelas, trechos de código e remissões no leitor escolhido. |
| Jupyter Notebook | Laboratório executável. O aluno pode alterar o código e refazer a análise a partir da leitura do capítulo. |

O Jupyter Book também é adequado para material computacional e suporta autoria em MyST. Aqui, a unidade editorial é o capítulo de prosa, e os notebooks já têm uma estrutura de laboratório. Quarto atende a essa divisão e gera as edições web e de impressão a partir do mesmo manuscrito. [Guia do Jupyter Book](https://jupyterbook.org/stable/) · [Formatos de saída no Quarto](https://quarto.org/docs/books/book-output.html)

## Geração e revisão

A partir da raiz do repositório, execute:

```bash
quarto render livro --to html
quarto preview livro
```

O HTML é gerado em `livro/_book/`. Para uma prova de impressão, instale o ambiente LaTeX indicado na [documentação do Quarto](https://quarto.org/docs/output-formats/pdf-basics.html) e execute `quarto render livro --to pdf`. Registre a versão do Quarto usada para fechar cada edição.

A geração do livro usa os resultados já conferidos nos notebooks. Para atualizar uma tabela ou afirmação baseada em código, execute primeiro o laboratório correspondente e compare os valores. O HTML e os demais arquivos gerados ficam fora do controle de versão. A edição usada em aula deve identificar a revisão do manuscrito e dos notebooks que a acompanham.
