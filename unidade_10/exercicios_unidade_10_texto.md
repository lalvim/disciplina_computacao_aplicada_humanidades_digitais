# U10-A08 — Exercícios de múltipla escolha

Escolha uma alternativa por questão e confira a justificativa no gabarito.

## Questão 1

D001 contém “Ana Ferreira”, e o catálogo registra P001. O que cada elemento representa?

- [ ] **A.** Dois identificadores de entidade.
- [ ] **B.** Uma categoria de função e uma posição.
- [ ] **C.** Uma menção textual e um identificador de entidade.
- [ ] **D.** Uma entidade e o identificador do documento.

## Questão 2

Qual resultado esperar de um dicionário que só contém variantes conhecidas ao ler um nome novo?

- [ ] **A.** Ele cria automaticamente um identificador estável.
- [ ] **B.** Ele detecta toda menção e só erra o tipo.
- [ ] **C.** Ele reconhece o nome se a data estiver no catálogo.
- [ ] **D.** Ele pode deixar a menção sem detectar.

## Questão 3

Uma regex encontra “12 de março de 1901”. O que isso demonstra?

- [ ] **A.** A data foi confirmada em fontes independentes.
- [ ] **B.** A cadeia corresponde ao padrão esperado.
- [ ] **C.** A frase se refere ao momento da fundação.
- [ ] **D.** O documento inteiro foi interpretado.

## Questão 4

Você quer permitir que outra pessoa confira uma menção numa matéria longa. O que deve guardar?

- [ ] **A.** Ano do documento e frequência do nome.
- [ ] **B.** Apenas o identificador canônico.
- [ ] **C.** Identificador do documento e limites da menção.
- [ ] **D.** Contagem de entidades e método de ordenação.

## Questão 5

Duas pessoas aparecem como “Ana F.” em fontes diferentes. O que fazer após normalizar?

- [ ] **A.** Mesclar as pessoas porque a chave é idêntica.
- [ ] **B.** Atribuir duas identidades só pela diferença de fonte.
- [ ] **C.** Escolher a pessoa com mais variantes.
- [ ] **D.** Comparar os candidatos com as pistas de cada ocorrência.

## Questão 6

O catálogo lista “Ana F.” e “Dra. Ana Ferreira” no mesmo registro. Como guardar o resultado?

- [ ] **A.** Preservar as duas formas originais e registrar P001 quando sustentado.
- [ ] **B.** Trocar as formas originais por P001 na fonte.
- [ ] **C.** Criar um ID novo para cada abreviatura.
- [ ] **D.** Guardar apenas a forma mais frequente.

## Questão 7

Por que rejeitar L002 para “Santa Rita” em D008?

- [ ] **A.** O termo aparece sem acento.
- [ ] **B.** O trecho identifica o nome como o de um vapor.
- [ ] **C.** Porto Claro aparece no mesmo trecho.
- [ ] **D.** Um identificador nunca pode aparecer duas vezes.

## Questão 8

Uma abreviatura tem dois candidatos e o trecho não os distingue. Qual registro é defensável?

- [ ] **A.** Manter a menção, os candidatos e a decisão em aberto.
- [ ] **B.** Escolher o primeiro candidato e marcar como confirmado.
- [ ] **C.** Apagar a ocorrência do corpus.
- [ ] **D.** Contar a ocorrência como compromisso com os dois vínculos.

## Questão 9

Ana e a Liga aparecem no mesmo parágrafo sem verbo que as relacione. O que podemos registrar?

- [ ] **A.** A coocorrência, com a unidade e o trecho.
- [ ] **B.** Um vínculo de filiação entre ambas.
- [ ] **C.** Uma fundação com ano desconhecido.
- [ ] **D.** Uma relação dirigida de Ana para a Liga.

## Questão 10

Em D001, o texto afirma que Ana fundou a Liga em 12 de março de 1901. Qual representação apoia um estudo de datas de fundação?

- [ ] **A.** Uma contagem anual de pessoas mencionadas.
- [ ] **B.** Uma linha por nome sem predicado.
- [ ] **C.** Uma linha de evento com papéis, data e trecho.
- [ ] **D.** Uma relação atemporal de proximidade.

## Questão 11

Como tratar “o jornal negou que Ana havia fundado a Liga”?

- [ ] **A.** Registrar fundação positiva com confiança média.
- [ ] **B.** Registrar coocorrência como confirmação da fundação.
- [ ] **C.** Representar a negação, sua autoria e a fonte.
- [ ] **D.** Excluir a negação e preservar somente o verbo.

## Questão 12

Qual par de campos ajuda a contestar uma linha de evento ambígua?

- [ ] **A.** Identificador do documento e trecho citado.
- [ ] **B.** Tamanho total da coleção e ano mais frequente.
- [ ] **C.** ID do algoritmo e número de colunas.
- [ ] **D.** Peso da rede e ID da comunidade.

## Questão 13

Foram propostas 12 menções; 11 coincidem com a referência. Qual é a precisão?

- [ ] **A.** 12/11.
- [ ] **B.** 11/12.
- [ ] **C.** 11 dividido pelo total de documentos.
- [ ] **D.** 11 dividido pelo total de menções de referência.

## Questão 14

Há 16 menções de referência, das quais 12 foram recuperadas. Qual é a revocação?

- [ ] **A.** 0,25.
- [ ] **B.** 1,33.
- [ ] **C.** 12 dividido pelo número de propostas.
- [ ] **D.** 0,75.

## Questão 15

Precisão é 1,0 e revocação é 0,5. Qual é aproximadamente o F1?

- [ ] **A.** 0,750.
- [ ] **B.** 0,500.
- [ ] **C.** 1,000.
- [ ] **D.** 0,667.

## Questão 16

Ao conferir a anotação de referência, duas especialistas divergem sobre o tipo de uma menção. O que fazer?

- [ ] **A.** Rever a regra e documentar a adjudicação.
- [ ] **B.** Trocar o rótulo pela previsão mais frequente.
- [ ] **C.** Contar qualquer previsão como acerto.
- [ ] **D.** Eliminar a classe do relatório de erros.

## Questão 17

“O vapor Santa Rita” é ligado à cidade L002. Como o engano pode chegar ao grafo?

- [ ] **A.** O grafo corrige o tipo a partir da posição visual.
- [ ] **B.** O erro desaparece se todas as arestas tiverem peso um.
- [ ] **C.** Somente o número de documentos muda.
- [ ] **D.** A cidade pode aparecer como participante de um evento da embarcação.

## Questão 18

A centralidade da Liga caiu após recuperar uma série de cartas. Qual verificação é prioritária?

- [ ] **A.** Substituir todas as medidas por grau.
- [ ] **B.** Conferir como o novo corpus e a extração alteraram nós e arestas.
- [ ] **C.** Interpretar a queda como perda histórica de influência.
- [ ] **D.** Retirar a fonte que mudou o ranking.

## Questão 19

Qual amostra é mais informativa para revisar uma regra recém-escrita?

- [ ] **A.** Somente os acertos mais fáceis.
- [ ] **B.** Ocorrências aceitas, rejeitadas e casos ambíguos selecionados com critério.
- [ ] **C.** Uma lista de nomes fora de seus documentos.
- [ ] **D.** Somente as linhas que já aparecem no gráfico.

## Questão 20

O erro de vinculação inviabiliza a pergunta do seu projeto. Qual produto cabe na oficina?

- [ ] **A.** Uma rede que suprima os casos difíceis sem registrá-los.
- [ ] **B.** Uma métrica sem exemplos para confirmar o método.
- [ ] **C.** Uma decisão de não adoção sustentada por casos e limites.
- [ ] **D.** Uma tabela com todas as ligações assumidas verdadeiras.
