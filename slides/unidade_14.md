---
marp: true
theme: humanidades
paginate: true
math: katex
size: 16:9
footer: "Computação Aplicada a Problemas em Humanidades Digitais · Unidade 14"
---

<!-- _class: capa -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Unidade 14

## Documentar e comunicar

**Problema orientador:** como transformar o relatório-notebook cumulativo em um projeto compreensível, verificável, compartilhável e intelectualmente honesto?

[Capítulo no livro](../livro/capitulos/14-comunicacao/capitulo.qmd) · [Guia e notebooks](../unidade_14/README.md)

---

# Agenda

1. Organizar documentação e histórico de decisões
2. Preparar ambiente e execução verificável
3. Comunicar resultados, intervalos e limites
4. Definir acesso, direitos e proteção
5. Consolidar o relatório-notebook e o pacote
6. Ensaiar a apresentação final do projeto

**Em aula:** exemplos guiados, atividades breves e oficina final. Use o capítulo e os notebooks para retomar os procedimentos.

---

# Ao final, você deverá conseguir…

- distinguir reprodução, replicação e reutilização;
- distribuir funções entre README, notebook, dicionário e proveniência;
- registrar ambiente, sementes, caminhos e versões;
- criar verificações substantivas de entradas e saídas;
- produzir figura autônoma e alegação calibrada;
- planejar acesso sem presumir abertura irrestrita;
- identificar combinações raras e limites do k-anonimato;
- entregar e apresentar o mesmo projeto cumulativo.

---

# Todas as unidades convergem aqui

O relatório-notebook final reúne:

1. pergunta humanística e operacionalização;
2. fontes, corpus, ética e proveniência;
3. preparação e exploração;
4. método e resultados;
5. avaliação, sensibilidade e vieses;
6. conclusão, limites e contribuição;
7. ambiente, referências e execução.

Não é um projeto novo: é a versão consolidada do mesmo percurso.

---

<!-- _class: exemplo -->

# Projeto fictício usado no fechamento

- [`manifesto_projeto.csv`](../unidade_14/dados/manifesto_projeto.csv): sete artefatos, seus papéis e níveis de acesso.
- [`resultados_comunicacao.csv`](../unidade_14/dados/resultados_comunicacao.csv): três estimativas acompanhadas por intervalos.
- **Finalidade:** testar documentação, execução, checks e comunicação visual.

O projeto e seus resultados foram criados para ensino. Não correspondem a pesquisa,
participantes ou desempenho reais.

---

<!-- _class: exemplo -->

# Manifesto e resultados do projeto

<div class="duas-colunas">

<div>

### [`manifesto_projeto.csv`](../unidade_14/dados/manifesto_projeto.csv)

| caminho | papel | acesso |
|---|---|---|
| README.md | documentação | aberto |
| relatorio.ipynb | análise | aberto |
| dados/processados.csv | dados derivados | restrito |

Cada linha representa um artefato; a justificativa foi omitida no quadro.

</div>

<div>

### [`resultados_comunicacao.csv`](../unidade_14/dados/resultados_comunicacao.csv)

| análise | estimativa | intervalo | alcance |
|---|---:|---|---|
| modelo principal | 0,71 | 0,64–0,77 | associação condicionada |
| sensibilidade | 0,68 | 0,59–0,75 | parcialmente sensível |
| baseline | 0,50 | 0,42–0,58 | referência simples |

Cada linha representa um resultado que deverá ser comunicado com limites.

</div>

</div>

---

# Registros fictícios de compartilhamento

- **Arquivo:** [`registros_compartilhamento.csv`](../unidade_14/dados/registros_compartilhamento.csv).
- **Unidade de observação:** oito registros com faixa etária, local, tema e documentos.
- Seis registros têm combinação única de quase-identificadores no exemplo.
- **Finalidade:** demonstrar risco de ligação e limites do k-anonimato.
- **Limite:** não há pessoas reais nem avaliação completa de anonimização.

As decisões de proteção são exemplos pedagógicos, não parecer jurídico ou ético.

---

<!-- _class: exemplo -->

# Como são os registros de compartilhamento?

### [`registros_compartilhamento.csv`](../unidade_14/dados/registros_compartilhamento.csv)

| id_pesquisa | faixa etária | local | tema | documentos |
|---|---|---|---|---:|
| R001 | 40–49 | Capital | tema A | 3 |
| R002 | 30–39 | Interior | tema B | 1 |
| R003 | 40–49 | Capital | tema A | 2 |

Cada linha representa um registro fictício. A combinação das colunas pode ser rara
mesmo quando nenhuma delas identifica uma pessoa isoladamente.

---

<!-- _class: exemplo -->

# Antes da teoria: “aqui funciona”

Um colega recebe o notebook final e encontra:

```python
dados = pd.read_csv("/home/ana/Desktop/base_final_agora_v3.csv")
```

<p class="fonte">Caminho fictício usado apenas como antipadrão; o arquivo não integra a base da unidade.</p>

Também faltam versões, dicionário, instruções e explicação sobre qual célula executar.

<p class="pergunta">O resultado está documentado se apenas o autor consegue reproduzi-lo?</p>

---

# O número final depende de uma cadeia

```text
pergunta → fontes → dados → transformações → ambiente
        → execução → resultados → avaliação → conclusão
```

Se um elo não pode ser compreendido ou verificado, a pessoa leitora não sabe:

- o que entrou;
- o que mudou;
- por que o número apareceu;
- até onde a conclusão vale.

---

<!-- _class: atividade -->

# U14-A01 · Reproduzir, replicar ou reutilizar?

**Modalidade:** duplas · **Em aula:** 8 min
**Produto:** três objetivos e seus requisitos documentais

Comparem:

1. reexecutar mesmos dados e código;
2. testar a análise em novos dados;
3. adaptar um componente para outra pesquisa.

Indiquem o que precisa ser compartilhado e o que pode permanecer restrito.

[Guia e notebooks da unidade](../unidade_14/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U14-A01

| Objetivo | O que outra pessoa precisa |
|---|---|
| Reproduzir a análise | Mesmos dados, código, ambiente e ordem de execução. |
| Replicar o estudo | Novos dados e um protocolo comparável ao estudo original. |
| Reutilizar um componente | Código, documentação e licença para adaptar o componente. |

Para dados restritos, documente como pedir acesso e quais verificações um exemplo sintético permite.

---

<!-- _class: divisor -->

# 1 · Como outra pessoa entra no projeto?

## Documentação e versionamento

---

# Notebook não substitui README

| Artefato | Função principal |
|---|---|
| README | orientar entrada, instalação, execução e limites |
| notebook | articular pergunta, código, saída e interpretação |
| dicionário | definir campos, unidades, categorias e ausências |
| proveniência | registrar origem, seleção e transformações |
| ambiente | declarar dependências e versões |
| licença/acesso | informar usos permitidos e restrições |

---

# O manifesto inventaria o projeto

![w:1040 centralizada Sete cartões mostram seis artefatos abertos e um conjunto de dados derivados restrito.](imagens/unidade_14/01_manifesto_acesso.svg)

Cada linha registra caminho, papel, nível de acesso e justificativa. Um arquivo
restrito continua fazendo parte do inventário.

---

# Acesso não é uma escolha binária

Possibilidades incluem:

- aberto;
- aberto com licença específica;
- acesso mediante solicitação;
- acesso em ambiente controlado;
- somente metadados e esquema;
- substituto sintético;
- não compartilhável, com justificativa.

“Não publicar” não significa “não documentar”.

---

# Registro de decisão explica a mudança

| Campo | Exemplo |
|---|---|
| decisão | excluir duplicatas exatas |
| motivo | mesma fonte e identificador |
| alternativa | manter e ponderar |
| impacto | 12 registros removidos |
| versão/data | v0.4, 22/10/2026 |

O histórico permite reconstruir por que o resultado atual difere do anterior.

---

# Versionamento preserva estados significativos

Boas práticas:

- mudanças pequenas e coerentes;
- mensagens que explicam intenção;
- dados brutos preservados quando permitido;
- derivados gerados por código;
- versões ou lançamentos identificáveis;
- registro de autoria e revisão.

`final_agora_v3_corrigido.ipynb` não é um histórico suficiente.

---

# O que não deve entrar no repositório

- senhas, tokens e chaves;
- caminhos pessoais desnecessários;
- dados restritos sem autorização;
- cópias redundantes de arquivos grandes;
- saídas intermediárias regeneráveis;
- informações que permitam reidentificação.

Use mecanismos apropriados de segredo e ignore arquivos locais sensíveis.

---

<!-- _class: atividade -->

# U14-A02 · Manifesto e registro de decisão

**Modalidade:** dupla com teste sem explicação oral · **Em aula:** 12 min
**Produto:** manifesto real e três decisões documentadas

Uma pessoa tenta localizar cada artefato e reconstruir as decisões apenas pelos
arquivos. Tudo que exigir memória do autor deve ser revisado.

Use o notebook [Notebook da atividade](../unidade_14/01_documentacao_e_versionamento.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U14-A02

**Exemplo de manifesto**

| Artefato | Papel |
|---|---|
| `dados/resultados_comunicacao.csv` | Guarda estimativas e intervalos. |
| Notebook | Calcula as saídas e liga o resultado à entrada. |
| README | Indica o ambiente e a ordem de execução. |

**Registro de decisão:** guarde versão do corpus, regra de exclusão de duplicatas e nível de acesso, com motivo, alternativa, impacto e versão. Peça ao colega para localizar os itens e reconstruir uma trajetória.

---

<!-- _class: divisor -->

# 2 · O que significa conseguir reexecutar?

## Ambiente, execução e verificações

---

# Três objetivos próximos, mas distintos

| Objetivo | Operação |
|---|---|
| reprodução | mesmos dados e procedimentos |
| replicação | nova coleta ou novo contexto |
| reutilização | adaptação de dados, código ou esquema |

Os termos variam entre áreas; defina explicitamente como serão usados no projeto.

---

# Uma execução limpa começa do zero

Procedimento:

1. reiniciar o ambiente;
2. obter uma cópia nova do projeto;
3. seguir apenas o README;
4. executar na ordem documentada;
5. registrar primeiro erro;
6. corrigir documentação ou código;
7. repetir até produzir as saídas esperadas.

---

# Ambiente é parte da análise

Registre:

- sistema e arquitetura quando relevantes;
- versão do Python;
- bibliotecas e versões;
- idioma, locale e codificação;
- ferramentas externas;
- data da execução;
- hardware quando influencia o resultado.

Versões exatas favorecem repetição; faixas controladas ajudam manutenção.

---

# Caminhos relativos favorecem portabilidade

**Frágil:**

```python
pd.read_csv("/home/ana/Desktop/base.csv")
```

**Portável:**

```python
from pathlib import Path
BASE = Path.cwd()
pd.read_csv(BASE / "dados" / "base.csv")
```

<p class="fonte">Os dois caminhos são exemplos de sintaxe, não arquivos da base fictícia.</p>

O projeto não deve depender do nome do usuário ou da pasta pessoal.

---

<!-- _class: exemplo -->

# O arquivo mudou. E a análise?

No livro, o CSV original confere com o **SHA-256** publicado. Ao acrescentar um espaço ao fim da cópia em memória, o resumo muda.

- O resumo responde se os bytes conferem com a referência.
- Os testes conferem propriedades da tabela e resultados esperados.
- A leitura do relatório confere se a interpretação continua sustentada.

**Discuta:** como distinguir uma reexportação de uma alteração que afeta o resultado?

[Código e saída das verificações](../livro/capitulos/14-comunicacao/capitulo.qmd#integridade-e-testes) · [CSV usado no teste](../livro/capitulos/14-comunicacao/dados/resultados_comunicacao.csv)

---

<!-- _class: gabarito -->

# Gabarito · Leitura do caso

Um SHA-256 diferente identifica uma alteração nos bytes. Abra as duas tabelas e compare colunas, contagens, valores e resultados após a leitura.

Se a análise se repetir com os mesmos resultados, registre a reexportação e atualize a referência junto da versão publicada.

---

# Checks transformam expectativas em verificações

Exemplos:

- número esperado de linhas;
- nomes e ordem das colunas;
- identificadores únicos;
- categorias permitidas;
- ausência dentro do limite;
- estimativa dentro do intervalo;
- arquivos de saída presentes.

Um check deve falhar com mensagem útil quando a suposição deixa de valer.

---

# A execução fictícia passa em quatro checks

![w:1040 centralizada Quatro verificações passam e um hash identifica os bytes do arquivo de resultados.](imagens/unidade_14/02_checks_execucao.svg)

Passar nos checks confirma expectativas declaradas; não substitui revisão substantiva.

---

<!-- _class: atividade -->

# U14-A03 · Teste de execução limpa

**Modalidade:** troca de notebooks entre duplas · **Em aula:** 12 min
**Produto:** log, primeiro erro, correção e três checks

Reinicie e execute tudo sem instrução oral. Registre tempo, ambiente, falha e
correção. Converta três suposições importantes em verificações automáticas.

Use o notebook [Notebook da atividade](../unidade_14/02_execucao_e_verificacoes.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U14-A03

**Execução-modelo:** em uma cópia limpa, anote versão, comando e tempo. Se a primeira falha for um caminho absoluto, substitua pelo caminho relativo documentado e repita.

**Três checks:** arquivo e colunas requeridas, quantidade esperada de registros e ordem limite inferior ≤ estimativa ≤ limite superior.

Registre esperado, observado, correção e resultado da segunda execução.

---

<!-- _class: divisor -->

# 3 · Como comunicar sem exagerar?

## Figura, incerteza e linguagem

---

# Uma figura autônoma responde perguntas básicas

- qual pergunta está sendo mostrada?
- que dados e população foram usados?
- qual unidade e denominador?
- o que representam pontos, linhas e cores?
- como a incerteza foi calculada?
- qual referência orienta a leitura?
- que limite acompanha a conclusão?

O código pode reproduzir a figura; a legenda deve permitir compreendê-la.

---

# Valor, faixa e referência aparecem juntos

![w:1040 centralizada Três estimativas com intervalos são apresentadas em escala de zero a um e comparadas à referência 0,50.](imagens/unidade_14/03_resultados_intervalos.svg)

O resultado principal é 0,71 com intervalo 0,64–0,77; a análise de sensibilidade
é 0,68 com faixa mais ampla, 0,59–0,75.

---

# O eixo altera a ênfase

![w:1040 centralizada Os mesmos valores 0,71 e 0,68 parecem próximos em escala completa e muito diferentes em eixo truncado.](imagens/unidade_14/04_eixo_truncado.svg)

A diferença continua sendo 0,03. Um eixo truncado pode mostrar detalhe, mas precisa
ser explícito, justificado e acompanhado da magnitude numérica.

---

# A força da frase deve acompanhar o desenho

| Nível | Formulação adequada |
|---|---|
| descrição | “na coleção, a proporção foi…” |
| associação | “X esteve associado a Y…” |
| previsão | “no teste reservado, o modelo previu…” |
| causalidade | “intervir em X alteraria Y…” |

Causalidade exige desenho e suposições próprios; não nasce do título do gráfico.

---

# Compare título forte e título calibrado

**Forte demais:**

> O método aumenta a participação cultural.

**Calibrado:**

> Na coleção fictícia, a estimativa do modelo ficou acima do baseline, com
> resultado parcialmente sensível às especificações.

O segundo título descreve evidência e condição sem inventar mecanismo causal.

---

<!-- _class: atividade -->

# U14-A04 · Figura, legenda e alegação

**Modalidade:** teste de leitura em dupla · **Em aula:** 10 min
**Produto:** figura revisada, legenda autônoma e conclusão calibrada

Uma pessoa vê apenas a figura e tenta reconstruir unidade, denominador, incerteza,
referência e alcance. O autor revisa tudo que não pôde ser inferido corretamente.

Use o notebook [Notebook da atividade](../unidade_14/03_visualizacao_incerteza_e_linguagem.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U14-A04

**Legenda-modelo:** “Estimativas fictícias e intervalos fornecidos para três análises. Eixo de 0 a 1. A linha marca a referência simples de 0,50.”

O modelo principal mostra 0,71 com faixa 0,64–0,77. Declare na versão final a unidade, o denominador e o método do intervalo. Peça ao leitor para localizar cada informação.

A frase deve informar o alcance simulado do exercício e as condições em que uma comparação substantiva seria válida.

---

<!-- _class: divisor -->

# 4 · O que pode ser compartilhado?

## Proteção, direitos e acesso responsável

---

# Remover nomes não basta

Uma combinação como:

```text
60–69 anos + Interior + tema raro
```

pode identificar um registro em um contexto pequeno, ainda que o nome tenha sido
retirado. Idade, local e tema funcionam como quase-identificadores.

---

# Seis de oito registros têm combinação única

![w:1040 centralizada Tabela visual mostra seis combinações únicas e dois registros que compartilham a mesma combinação de faixa, local e tema.](imagens/unidade_14/05_combinacoes_raras.svg)

O exemplo é didático. Em dados reais, a análise exigiria contexto, atacantes
plausíveis, fontes auxiliares e consequências.

---

# k-anonimato tem limites importantes

Mesmo com $k$ maior, ainda pode haver:

- atributo sensível igual em todo o grupo;
- ligação com base externa;
- informação revelada pelo contexto;
- dano coletivo;
- uso incompatível com consentimento;
- reidentificação por variáveis não consideradas.

É um diagnóstico parcial, não selo de anonimização.

---

# Direitos variam por artefato

Verifique separadamente:

- fonte original;
- transcrição;
- fotografia ou fac-símile;
- metadados;
- base derivada;
- código;
- figuras;
- texto do relatório.

Possuir acesso não significa possuir direito de redistribuição.

---

<!-- _class: atividade -->

# U14-A05 · Plano de compartilhamento

**Modalidade:** trio — pesquisador, participante e curador · **Em aula:** 12 min
**Produto:** matriz de acesso e substitutos reproduzíveis

Classifiquem cada artefato como aberto, restrito ou não compartilhável. Registrem
direito, risco, transformação, acesso e alternativa possível.

Use o notebook [Notebook da atividade](../unidade_14/04_protecao_direitos_e_compartilhamento.ipynb).

---

<!-- _class: gabarito -->

# Gabarito · U14-A05

| Acesso | Exemplo | Condição ou alternativa |
|---|---|---|
| Aberto | Código e dicionário | Retire dados pessoais, registre direitos e publique com licença. |
| Restrito | Transcrições com risco de identificação | Autorize conforme as condições acordadas e documente o risco residual. |
| Sem redistribuição | Gravações cuja autorização limita o uso | Ofereça dados sintéticos ou agregados autorizados para executar o fluxo. |

Registre para cada artefato os direitos, o risco, a transformação e a perda analítica.

---

<!-- _class: divisor -->

# 5 · Oficina final

## Projeto reprodutível e apresentação

---

# Estrutura do relatório-notebook

1. pergunta, contribuição e contexto humanístico;
2. fontes, corpus, critérios, ética e proveniência;
3. preparação e decisões reproduzíveis;
4. exploração e método escolhido;
5. resultados com figuras, tabelas e casos;
6. avaliação, sensibilidade, vieses e limites;
7. conclusão calibrada e próximos passos;
8. referências, ambiente e execução.

---

# Verificação final em ambiente limpo

- execute do início ao fim;
- confirme caminhos relativos;
- remova dependência de estado oculto;
- verifique versões e sementes;
- teste checks e mensagens de erro;
- limpe credenciais e dados não autorizados;
- confirme que figuras e tabelas correspondem ao texto;
- registre versão entregue.

---

<!-- _class: atividade -->

# U14-A06 · Versão final cumulativa

**Modalidade:** projeto individual ou grupo do projeto · **Em aula:** 45 min
**Produto:** versão final do mesmo relatório-notebook e pacote autorizado

Entregue notebook evoluído, dados compartilháveis ou substitutos, dicionário,
proveniência, requisitos, README, licença e identificador de versão.

[Guia e notebooks da unidade](../unidade_14/README.md)

---

<!-- _class: gabarito -->

# Gabarito da oficina · U14-A06

**Exemplo de entrega.**

**Pacote-modelo:** notebook identificado por versão, README com passo a passo, dependências, dicionário, proveniência, licença e dados permitidos ou sintéticos.

**Conferência:** reexecute em cópia limpa. A pessoa que verifica consegue ligar um resultado à entrada e à operação que o gerou.

**Entrega:** guarde a conclusão, a ressalva de validade e a condição de acesso no mesmo relatório-notebook.

---

# Uma apresentação de 7 minutos exige escolha

Sugestão de sequência:

1. problema e contribuição — 1 min;
2. corpus e método — 1 min;
3. resultado principal — 2 min;
4. caso ou fonte — 1 min;
5. validade e limite — 1 min;
6. contribuição e próximo passo — 1 min.

Não tente narrar todas as células do notebook.

---

<!-- _class: atividade -->

# U14-A07 · Banca simulada

**Modalidade:** apresentação de 7 minutos + perguntas · **Em aula:** 20 min
**Produto:** respostas registradas e ajuste final

Apresente problema, dados, método, resultado, caso, validade, limite e contribuição.
Os pares fazem duas perguntas; o autor registra resposta e mudança implementada.

[Guia e notebooks da unidade](../unidade_14/README.md)

---

<!-- _class: gabarito -->

# Gabarito · U14-A07

| Pergunta da banca | Resposta-modelo | Ajuste no trabalho |
|---|---|---|
| O padrão se mantém se o recorte mudar? | Mostre a análise de sensibilidade e o que ela sustenta. | Limite a frase às especificações verificadas. |
| Como conferir sem acesso ao corpus? | Mostre o procedimento de acesso ou o substituto sintético e descreva o que pode ser verificado. | Acrescente ao README a versão dos dados e a localização do caso que sustenta a conclusão. |

---

# Retorno ao exemplo inicial

O caminho absoluto foi substituído por estrutura relativa; agora há:

- README;
- manifesto;
- dicionário e proveniência;
- ambiente registrado;
- execução limpa;
- checks;
- acesso justificado;
- conclusão com limites.

“Aqui funciona” torna-se “outra pessoa consegue compreender e verificar”.

---

<!-- _class: atividade -->

# Saída · A promessa do projeto

**Modalidade:** individual · **Tempo:** 5 minutos  
**Produto:** declaração final em quatro frases

Complete:

1. “Este projeto contribui ao mostrar…”
2. “A evidência principal é…”
3. “A conclusão vale sob…”
4. “Outra pessoa pode verificar por meio de…”

---

<!-- _class: gabarito -->

# Gabarito · Resposta de saída

“Este projeto mostra como a composição do acervo afeta a frequência de um tema. A evidência é a comparação dos mesmos jornais entre períodos. A conclusão vale para o recorte descrito. Outra pessoa pode conferir o notebook, a tabela e os critérios publicados.”

---

# Referências — 1/2

- WILSON, G. et al. Good Enough Practices in Scientific Computing. *PLOS
  Computational Biology*, 13(6), 2017. <https://doi.org/10.1371/journal.pcbi.1005510>
- RULE, A. et al. Ten Simple Rules for Writing and Sharing Computational Analyses
  in Jupyter Notebooks. *PLOS Computational Biology*, 15(7), 2019.
  <https://doi.org/10.1371/journal.pcbi.1007007>
- PENG, R. D. Reproducible Research in Computational Science. *Science*,
  334(6060), p. 1226–1227, 2011. <https://doi.org/10.1126/science.1213847>

---

# Referências — 2/2

- WILKINSON, M. D. et al. The FAIR Guiding Principles. *Scientific Data*, 3,
  160018, 2016. <https://doi.org/10.1038/sdata.2016.18>
- CARROLL, S. R. et al. The CARE Principles for Indigenous Data Governance.
  *Data Science Journal*, 19, 43, 2020. <https://doi.org/10.5334/dsj-2020-043>
- CLEVELAND, W. S.; MCGILL, R. Graphical Perception. *JASA*, 79(387),
  p. 531–554, 1984. <https://doi.org/10.1080/01621459.1984.10478080>
- BRUNTON, F.; NISSENBAUM, H. *Obfuscation*. MIT Press, 2015.
