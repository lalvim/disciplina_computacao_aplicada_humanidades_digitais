# Capítulo 14 · Revisão integral e matriz de cobertura

**Rodada editorial interna de 30 de novembro de 2026.** Foram confrontados o [capítulo](../../capitulos/14-comunicacao/capitulo.qmd), a [ementa](../../../notes/contexto_disciplina.md#unidade-14--como-documentar-e-comunicar-uma-pesquisa-computacional), os seis [notebooks da Unidade 14](../../../unidade_14/README.md), os arquivos de entrada e as referências citadas.

| Perfil | Evidência examinada e ajuste |
|---|---|
| Arquitetura editorial | A abertura retoma a auditoria do Capítulo 13 pelo olhar de quem recebe a figura. A localização dos arquivos conduz à versão, a versão à execução, a execução à leitura dos valores, e a busca pelos casos ao plano de acesso. O encerramento volta à pergunta do leitor e remete às trilhas e ao Capítulo 1. |
| Rigor metodológico | Separei presença no manifesto, identidade dos bytes e testes de conteúdo. O CSV de resultados oferece limites sem método, denominador ou definição de métrica. Removi inferências de confiança ou superioridade e indiquei que um contraste requer avaliação própria. |
| Humanidades Digitais, fontes e ética | O caso de história oral põe em relação as condições do acervo, a exposição de participantes e o acesso. Explicitei o alcance do diagnóstico de unicidade, a diferença entre dados sintéticos e fontes reais e o contexto indígena dos princípios CARE. |
| Didática e leitura autônoma | O capítulo define os cinco arquivos e seus limites antes de usá-los. Os casos comentados retomam as evidências do próprio livro. A contagem sem a idade acrescenta uma alteração verificável e uma decisão a discutir. |
| Reprodutibilidade computacional | Os quatro blocos foram executados com os dados distribuídos. O manifesto declara sete itens, um restrito. O resumo de referência confere e a cópia alterada em memória diverge. O gráfico reproduz as três estimativas e seus limites. As contagens observadas de registros únicos foram seis e quatro. A regra de fim de linha LF também cobre a cópia do CSV no livro. |
| Edição acadêmica e referências | As práticas de documentação remetem a Rule e Wilson. FAIR e CARE apontam às publicações de Wilkinson e Carroll. As passagens sobre anonimização e direitos autorais remetem aos artigos das leis brasileiras no texto oficial. |
| Edição digital e acessibilidade | Sete figuras com texto alternativo, nove tabelas textuais e quatro códigos com legendas e remissões numeradas. As estimativas e seus limites também aparecem em tabela. Os cinco arquivos didáticos têm links locais. |
| Cobertura curricular e dos notebooks | A matriz confere 14 itens, o produto da ementa, os seis notebooks e as figuras, inclusive a saída gráfica executada. |

## Matriz de cobertura da ementa

| Item | Evidência no livro |
|---|---|
| 1. Notebooks computacionais | [Função dos arquivos e narrativa computacional](../../capitulos/14-comunicacao/capitulo.qmd#documentacao-versionamento) |
| 2. Código documentado | [Histórico de decisões e documentação das operações](../../capitulos/14-comunicacao/capitulo.qmd#historico-de-decisoes) |
| 3. Dicionário de dados | [Dicionário dos registros fictícios](../../capitulos/14-comunicacao/capitulo.qmd#tbl-u14-dicionario) |
| 4. Registro das etapas | [Proveniência](../../capitulos/14-comunicacao/capitulo.qmd#documentacao-versionamento) e [registro de divergência](../../capitulos/14-comunicacao/capitulo.qmd#integridade-e-testes) |
| 5. Versionamento | [Commits, tags e decisões](../../capitulos/14-comunicacao/capitulo.qmd#historico-de-decisoes) |
| 6. Reprodutibilidade | [Reprodução, replicação e reuso](../../capitulos/14-comunicacao/capitulo.qmd#reproducao-compartilhamento) e [execução limpa](../../capitulos/14-comunicacao/capitulo.qmd#execucao-limpa) |
| 7. Visualização responsável | [Escala, símbolos, casos e legenda](../../capitulos/14-comunicacao/capitulo.qmd#visualizacao-e-incerteza) |
| 8. Comunicação da incerteza | [Gráfico, limites e condição para estimar um contraste](../../capitulos/14-comunicacao/capitulo.qmd#fig-u14-intervalos) |
| 9. Associação, explicação, predição e causalidade | [Formulações e evidências](../../capitulos/14-comunicacao/capitulo.qmd#linguagem-e-alcance) |
| 10. Proteção de dados | [Avaliação e plano de acesso](../../capitulos/14-comunicacao/capitulo.qmd#protecao-e-acesso) |
| 11. Anonimização | [Quase-identificadores, unicidade e limites da transformação](../../capitulos/14-comunicacao/capitulo.qmd#combinacoes-raras) |
| 12. Direitos autorais | [Titularidade, licença, atribuição e reprodução](../../capitulos/14-comunicacao/capitulo.qmd#governanca-da-entrega) |
| 13. Compartilhamento responsável | [Modalidades, governança e condições de verificação](../../capitulos/14-comunicacao/capitulo.qmd#tbl-u14-acesso) |
| 14. Estrutura de relatório acadêmico | [Estrutura do relatório-notebook](../../capitulos/14-comunicacao/capitulo.qmd#estrutura-relatorio) |
| Produto. Versão reprodutível e preparação da apresentação | [Pacote, fala de sete minutos, banca e oficina de 90 minutos](../../capitulos/14-comunicacao/capitulo.qmd#oficina-comunicacao) |

## Percurso dos notebooks e inventário visual

| Origem | Conteúdo conferido | Figura no livro |
|---|---|---|
| 00 · Guia | Cadeia da afirmação, usos distintos, inventário e produto cumulativo. | [14.1](../../capitulos/14-comunicacao/capitulo.qmd#fig-u14-projeto) |
| 01 · Documentação | README, manifesto, dicionário, proveniência, registro de decisão, versionamento, FAIR e CARE. | [14.2](../../capitulos/14-comunicacao/capitulo.qmd#fig-u14-documentacao) |
| 02 · Reexecução | Dependências, caminhos, semente, execução limpa, resumo de referência, alteração simulada, testes e registro de divergência. | [14.3](../../capitulos/14-comunicacao/capitulo.qmd#fig-u14-execucao) |
| 03 · Comunicação | Estimativas, limites, referência, escala, legenda autônoma, casos e linguagem. O livro explicita que o CSV contém análises resumidas sem registros individuais por estimativa. | [14.4](../../capitulos/14-comunicacao/capitulo.qmd#fig-u14-comunicacao), [14.5](../../capitulos/14-comunicacao/capitulo.qmd#fig-u14-intervalos) |
| 04 · Compartilhamento | Combinações raras, limites de frequência, técnicas de redução de exposição, direitos, modalidades de acesso e retenção. | [14.6](../../capitulos/14-comunicacao/capitulo.qmd#fig-u14-acesso) |
| 05 · Oficina | Relatório cumulativo, pacote, execução, cronograma, apresentação, banca e critérios finais. | [14.7](../../capitulos/14-comunicacao/capitulo.qmd#fig-u14-fechamento) |

Os seis esquemas foram incorporados a partir dos SVGs da unidade. A Figura 14.5 foi regenerada com os valores e a escala integral do Notebook 03, rótulos em português e as três barras de intervalo. A tabela adjacente preserva os números exatos. As atividades foram retomadas em exemplos guiados, exercício de leitura do gráfico, plano de acesso e oficina. Os dados do livro são cópias dos cinco arquivos da unidade.

## Decisão

Aprovado para leitura-piloto com pendências. A prova HTML passou pela conferência de legendas, remissões e arquivos locais. Em Chromium, a navegação por teclado e a abertura das figuras e do arquivo de proveniência funcionaram sem rede. A página foi verificada em três larguras e passou pela checagem automatizada com axe. Os oito destinos da unidade no GitHub responderam com sucesso. A leitura externa e a conferência manual com leitor de tela permanecem pendentes para o fechamento editorial.
