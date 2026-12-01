# Dados e ambiente das aplicações

Todos os arquivos deste diretório foram montados para os estudos de caso do Capítulo 15. Lugares, decisões, registros escolares, contagens, passagens e versões do poema são fictícios. Os anos situam os exemplos e as fontes podem ser consultadas no próprio diretório. O texto e o laboratório usam esses arquivos em UTF-8.

| Arquivo | Unidade e cobertura | Campos |
|---|---|---|
| [direito.csv](direito.csv) | Sete passagens, uma por decisão fictícia. | `id` identifica a passagem. `trecho` contém o texto didático integral. |
| [perguntas-direito.csv](perguntas-direito.csv) | Três consultas anotadas para o exercício. | `id` e `pergunta` identificam a consulta. `termos` e `conceitos` listam itens separados por barra vertical. `evidencia` identifica a passagem pertinente. Campo vazio significa que a anotação não encontrou evidência no conjunto. |
| [vocabulario-direito.csv](vocabulario-direito.csv) | Dez pares de conceito e expressão. | `conceito` nomeia a categoria de busca. `expressao` informa a frase reconhecida pela regra. O vocabulário serve apenas a este caso. |
| [educacao.csv](educacao.csv) | Vinte escolas fictícias, dez urbanas e dez rurais. | `escola` identifica a linha. `localizacao` distingue as duas categorias. `biblioteca_funciona` aceita `sim`, `não` e vazio, que indica ausência de resposta. |
| [turismo.csv](turismo.csv) | Quarenta e oito registros, um por atrativo e mês em 2023 e 2024. | `atrativo` distingue Mirante e Museu. `ano` e `mes` formam a data. `visitas` registra a contagem, incluindo zero. Um campo vazio indica mês sem registro. |
| [historia.csv](historia.csv) | Dez passagens em dois períodos fictícios. | `id`, `periodo` e `jornal` identificam passagem, grupo temporal e publicação. `texto` contém o trecho inteiro usado nas contagens. |
| [economia.csv](economia.csv) | Quarenta e oito meses consecutivos de um município fictício. | `mes` segue o formato ano-mês. `admissoes` conta admissões formais simuladas. A série combina sazonalidade, crescimento e uma queda simulada em maio de 2021. |
| [letras.csv](letras.csv) | Seis versos de duas edições fictícias de *À margem*. | `verso` indica a posição na transcrição. `E1` e `E2` contêm o verso completo, com grafia e pontuação originais do exercício. |
| [geografia.csv](geografia.csv) | Seis municípios de uma malha fictícia de duas linhas por três colunas. | `municipio` identifica a área. `regiao` agrupa Oeste e Leste, e `faixa` indica o recorte alternativo Norte e Sul. `coluna` e `linha` localizam a célula do mapa, a partir de zero no canto inferior esquerdo. `votos_candidatura` e `votos_validos` são contagens em votos. |
| [ciencias-sociais.csv](ciencias-sociais.csv) | Quarenta respostas fictícias de moradores adultos, vinte por bairro. | `id` identifica a resposta. `bairro` localiza o respondente. `membro_associacao` registra a filiação declarada no momento da entrevista. `participou_reuniao` registra comparecimento declarado a pelo menos uma reunião pública sobre serviços do bairro nos três meses anteriores. As duas respostas aceitam `sim` e `não`. |

## Reexecutar os oito casos

Na edição HTML baixada, abra [laboratorio.ipynb](../laboratorio.ipynb) em Jupyter na pasta do capítulo, ao lado de [analises.py](../analises.py) e deste diretório de dados. Execute as células em ordem. As duas figuras também são produzidas pelo notebook. A execução editorial usou Python 3.10.12, NumPy 2.2.6 e Matplotlib 3.10.9. O repositório da disciplina inclui JupyterLab, NumPy e Matplotlib em suas dependências.
