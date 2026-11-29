"""Constrói a Unidade 10 — extração estruturada de textos."""
from __future__ import annotations
import csv,json,re
from pathlib import Path
from textwrap import dedent
from apoio_colab import adicionar_link_na_abertura,preparacao_colab,tabela_links_colab
from apoio_leitura import inserir_leitura
RAIZ=Path(__file__).resolve().parents[1]; U=RAIZ/"unidade_10"; D=U/"dados"
def md(s): return {"cell_type":"markdown","metadata":{},"source":dedent(s).strip().splitlines(keepends=True)}
def code(s): return {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":dedent(s).strip().splitlines(keepends=True)}
LEITURAS = {
    0: (
        "Acompanhe uma alegação em quatro etapas",
        "Em D001, o texto menciona Ana Ferreira e a Liga Aurora e atribui à primeira a fundação da "
        "segunda. Encontrar as expressões, decidir quais entidades designam, registrar a ação e "
        "verificar o resultado são quatro tarefas distintas. No fim da unidade, sua tabela deve "
        "permitir ao leitor reconstruir cada decisão e voltar ao trecho que a motivou.",
    ),
    1: (
        "Uma menção precisa de endereço no documento",
        "Imagine que alguém queira conferir se “Liga Aurora” em D001 é uma organização ou parte de "
        "outro nome. A posição inicial e final permite recuperar a expressão exata e ler seu "
        "entorno. O dicionário oferece tipos para formas conhecidas. A expressão regular de datas "
        "procura um padrão de escrita e pode encontrar algo mesmo sem uma entrada de catálogo.",
        "Em D001, a extração devolve “Ana Ferreira” entre as posições 24 e 36, começando em zero e "
        "excluindo o limite final. O recorte `texto[24:36]` reconstrói a forma. A mesma "
        "demonstração encontra três datas, mas essa contagem mede as formas reconhecidas, não "
        "todas as datas que o corpus pode conter. Uma menção localizada ainda pode apontar para o "
        "referente errado. O capítulo seguinte usa “Santa Rita” para mostrar por quê.",
    ),
    5: (
        "Audite uma linha antes de ampliar a extração",
        "Escolha um trecho próprio e registre a forma encontrada, o candidato a identidade, os "
        "papéis e o estatuto da alegação. Dê a outra pessoa somente a linha e o identificador do "
        "documento e peça que reconstrua a evidência. Se ela chegar a outro vínculo ou evento, "
        "documente a divergência. Uma data ou localização resultante dessa tabela só poderá "
        "alimentar a Unidade 11 se sua origem estiver clara.",
    ),
}


def salvar(nome,cs,dados=True):
    out=[adicionar_link_na_abertura(cs[0],U.name,nome)]; out+=([code(preparacao_colab(U.name))] if dados else []); out+=cs[1:]
    leitura = LEITURAS.get(int(nome[:2]))
    if leitura:
        inserir_leitura(out, *leitura)
    (U/nome).write_text(json.dumps({"cells":out,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python","version":"3"}},"nbformat":4,"nbformat_minor":5},ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
def dados():
    D.mkdir(parents=True,exist_ok=True)
    textos=[
    ("D001",1901,"Gazeta Aurora","Em 12 de março de 1901, Ana Ferreira fundou a Liga Aurora em Porto Claro."),
    ("D002",1902,"Gazeta Aurora","A Liga Aurora inaugurou a Escola Livre em Porto Claro, dirigida por Bento Reis."),
    ("D003",1903,"Correio do Norte","Bento Reis escreveu a Ana Ferreira sobre a Escola Livre em 4 de maio de 1903."),
    ("D004",1904,"Jornal Horizonte","A médica Ana Ferreira visitou o Hospital Central de Santa Rita."),
    ("D005",1905,"Jornal Horizonte","A Associação Aurora promoveu conferência no Teatro União em Santa Rita."),
    ("D006",1906,"Correio do Norte","O professor Caio Martins assumiu a Escola Livre de Porto Claro."),
    ("D007",1907,"Gazeta Aurora","Ana F. participou da reunião da Liga Aurora no Teatro União."),
    ("D008",1908,"Jornal Horizonte","O vapor Santa Rita chegou a Porto Claro; não se trata da cidade homônima."),
    ("D009",1909,"Correio do Norte","Dora Silva deixou a Biblioteca Popular e ingressou na Liga Aurora."),
    ("D010",1910,"Gazeta Aurora","A Liga Aurora realizou campanha com o Hospital Central em Porto Claro."),
    ("D011",1911,"Jornal Horizonte","Caio Martins falou com Dora Silva na Biblioteca Popular."),
    ("D012",1912,"Correio do Norte","Em 7 de julho de 1912, a Escola Livre contratou Eva Lima."),]
    with (D/"documentos.csv").open("w",encoding="utf-8",newline="") as f: w=csv.writer(f);w.writerow(["id_documento","ano","fonte","texto"]);w.writerows(textos)
    autoridade=[("P001","Ana Ferreira","PESSOA","Ana F.;Dra. Ana Ferreira"),("P002","Bento Reis","PESSOA","Bento R."),("P003","Caio Martins","PESSOA","Caio M."),("P004","Dora Silva","PESSOA","Dora S."),("P005","Eva Lima","PESSOA","Eva L."),("O001","Liga Aurora","ORGANIZACAO","Associação Aurora"),("O002","Escola Livre","ORGANIZACAO",""),("O003","Hospital Central","ORGANIZACAO",""),("O004","Teatro União","ORGANIZACAO",""),("O005","Biblioteca Popular","ORGANIZACAO",""),("L001","Porto Claro","LUGAR",""),("L002","Santa Rita","LUGAR","cidade de Santa Rita")]
    with (D/"autoridades.csv").open("w",encoding="utf-8",newline="") as f: w=csv.writer(f);w.writerow(["id_entidade","nome_canonico","tipo","variantes"]);w.writerows(autoridade)
    ouro=[("D001","Ana Ferreira","P001","PESSOA"),("D001","Liga Aurora","O001","ORGANIZACAO"),("D001","Porto Claro","L001","LUGAR"),("D002","Liga Aurora","O001","ORGANIZACAO"),("D002","Escola Livre","O002","ORGANIZACAO"),("D002","Porto Claro","L001","LUGAR"),("D002","Bento Reis","P002","PESSOA"),("D007","Ana F.","P001","PESSOA"),("D007","Liga Aurora","O001","ORGANIZACAO"),("D007","Teatro União","O004","ORGANIZACAO"),("D008","Santa Rita","","OUTRO"),("D008","Porto Claro","L001","LUGAR")]
    with (D/"anotacao_ouro.csv").open("w",encoding="utf-8",newline="") as f: w=csv.writer(f);w.writerow(["id_documento","mencao","id_entidade","tipo"]);w.writerows(ouro)
    (D/"proveniencia.json").write_text(json.dumps({"natureza":"dados inteiramente fictícios","finalidade":"NER, vinculação, relações e eventos","ambiguidade":"Santa Rita é cidade em D004/D005 e nome de embarcação em D008","limite":"não sustenta afirmações históricas reais"},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def svg(nome,titulo,etapas,rodape):
    n=len(etapas);w=190;gap=(920-n*w)/max(1,n-1);a=[]
    for i,e in enumerate(etapas):
        x=40+i*(w+gap);a.append(f'<rect x="{x:.0f}" y="82" width="{w}" height="112" rx="14" fill="#f4f0e6" stroke="#294c60" stroke-width="2"/><text x="{x+w/2:.0f}" y="140" text-anchor="middle" font-size="17">{e}</text>')
        if i<n-1:a.append(f'<path d="M{x+w+5:.0f} 140 H{x+w+gap-8:.0f}" stroke="#a44a3f" stroke-width="3" marker-end="url(#a)"/>')
    (U/"imagens"/nome).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="280" role="img" aria-labelledby="title desc"><title id="title">{titulo}</title><desc id="desc">{rodape}</desc><defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#a44a3f"/></marker></defs><rect width="100%" height="100%" fill="#fffdf8"/><text x="500" y="40" text-anchor="middle" font-size="25" font-weight="bold">{titulo}</text>{"".join(a)}<text x="500" y="245" text-anchor="middle" font-size="16">{rodape}</text></svg>',encoding="utf-8")
def guia():return [md('''# Unidade 10 — Guia de estudo
## Como transformar textos em informações estruturadas?

Extração identifica menções e propõe registros; não converte linguagem em fatos sem
mediação. Distinguiremos **menção** (forma no texto), **entidade** (referente
hipotético) e **registro** (representação criada pela pesquisa).

![Percurso do texto à validação.](imagens/00_percurso_extracao.svg)'''),md('''## Percurso

| Notebook | Problema | Produto |
|---|---|---|
| 00 | O que está sendo extraído? | contrato de representação |
| 01 | Como localizar pessoas, organizações, lugares e datas? | menções por regras/dicionário |
| 02 | Duas formas referem-se à mesma entidade? | vinculação auditável |
| 03 | Como representar ações e vínculos? | tabelas de relações e eventos |
| 04 | Como medir e corrigir erros? | avaliação e rede derivada |
| 05 | O método serve ao projeto? | incremento ou não adoção |'''),code('''import json,pandas as pd
documentos=pd.read_csv("dados/documentos.csv"); autoridades=pd.read_csv("dados/autoridades.csv")
print(json.loads(open("dados/proveniencia.json",encoding="utf-8").read())["natureza"])
display(documentos.head(3));display(autoridades.head(3))'''),md('''### U10-A01 — Discussão — menção, entidade ou fato?

**Dinâmica (15 minutos):** classifique “Ana F.”, P001 e “Ana fundou a Liga” como
menção, entidade ou afirmação extraída. Diga que evidência e incerteza cada registro
deve preservar. **Resposta:** escreva aqui.

## Passagem

Com as camadas separadas, começaremos pela tarefa mais local: localizar sequências que
podem ser nomes ou datas, preservando documento e forma original.''')]
def ner():return [md('''# Reconhecimento de entidades nomeadas

NER localiza e tipifica menções. Regras são transparentes e frágeis; dicionários têm
alta precisão no domínio conhecido e baixa cobertura de novidades; modelos aprendem
padrões, mas exigem dados e avaliação. Aqui combinaremos regex e autoridade local.

![Regras, dicionários e modelos oferecem coberturas distintas.](imagens/01_metodos_ner.svg)'''),code('''import re,pandas as pd
docs=pd.read_csv("dados/documentos.csv"); aut=pd.read_csv("dados/autoridades.csv").fillna("")
mapa={}
for _,r in aut.iterrows():
    for forma in [r.nome_canonico,*[x for x in r.variantes.split(";") if x]]: mapa[forma]=(r.id_entidade,r.tipo,r.nome_canonico)
padrao=re.compile("|".join(sorted(map(re.escape,mapa),key=len,reverse=True)))
extracoes=[]
for _,d in docs.iterrows():
    for m in padrao.finditer(d.texto):
        ident,tipo,canon=mapa[m.group()];extracoes.append([d.id_documento,m.group(),m.start(),m.end(),ident,tipo,canon,"dicionário"])
    for m in re.finditer(r"\\b\\d{1,2} de [a-zç]+ de \\d{4}\\b",d.texto.lower()): extracoes.append([d.id_documento,d.texto[m.start():m.end()],m.start(),m.end(),"","DATA","","regex"])
entidades=pd.DataFrame(extracoes,columns=["id_documento","mencao","inicio","fim","id_entidade","tipo","nome_canonico","metodo"])
display(entidades.head(12));display(entidades.tipo.value_counts())'''),md('''A posição inicial/final torna a extração rastreável. O dicionário não encontra nomes
novos; a regex de data não compreende calendários, apenas padrões. Um modelo treinado
poderia ampliar cobertura, mas seus erros continuariam exigindo amostra anotada.

### U10-A02 — Atividade integrada — cobertura e falsos positivos

Leia todos os documentos, marque uma menção perdida e um possível falso positivo,
proponha regra ou entrada de dicionário e explique o novo erro que ela pode criar.
**Dinâmica (25 minutos):** duplas, uma amplia cobertura e outra tenta quebrar a regra.
**Resposta:** escreva aqui.

## Passagem

Localizar “Ana F.” ainda não informa se é Ana Ferreira. O notebook seguinte separa
normalização gráfica de vinculação a um referente.''')]
def vinculo():
    return [
    md('''# Desambiguação e vinculação de entidades

Quando dois documentos usam nomes diferentes, em que condições podemos reuni-los como evidência sobre a mesma pessoa? Vamos comparar uma abreviatura que o catálogo ajuda a resolver com um nome que exige voltar ao trecho.

![Menções variantes convergem para um identificador, enquanto homônimos exigem contexto.](imagens/02_vinculacao.svg)'''),
    md('''## 1. Da forma escrita ao candidato de identidade

No capítulo anterior, localizamos menções e guardamos a posição delas no texto. Isso permite encontrar de novo a expressão “Ana F.” em D007. Para estudar a participação de Ana Ferreira em instituições, precisamos decidir se essa expressão e o nome por extenso apontam para a mesma pessoa.

Um catálogo de autoridade registra um identificador estável para cada entidade e reúne as formas pelas quais ela pode aparecer. Na demonstração, a função de normalização remove acentos e pontuação, converte as letras em minúsculas e limpa espaços das extremidades. Assim, “Ana F.” vira `ana f`. O índice associa essa chave a `P001` porque a variante está cadastrada. Se a variante faltasse no catálogo, normalizar a grafia por si só não associaria a abreviatura ao nome completo.

Antes de ler a tabela, tente prever duas coisas: quais formas podem receber o mesmo identificador e se o programa consegue decidir o sentido de “Santa Rita” em uma frase. O índice abaixo guarda um identificador por chave. Em um catálogo com nomes ambíguos, precisaríamos guardar todos os candidatos compatíveis para poder compará-los depois.'''),
    code('''import pandas as pd,re,unicodedata
docs=pd.read_csv("dados/documentos.csv");aut=pd.read_csv("dados/autoridades.csv").fillna("")
def normalizar(s):
    s=unicodedata.normalize("NFKD",s);return re.sub(r"[^a-z0-9 ]","",s.encode("ascii","ignore").decode().lower()).strip()
indice={}
for _,r in aut.iterrows():
    for f in [r.nome_canonico,*[x for x in r.variantes.split(";") if x]]: indice[normalizar(f)]=r.id_entidade
teste=pd.DataFrame({"mencao":["Ana F.","Dra. Ana Ferreira","Associação Aurora","Santa Rita" ]})
teste["forma_normalizada"]=teste.mencao.map(normalizar);teste["id_proposto"]=teste.forma_normalizada.map(indice)
display(teste)'''),
    md('''<!-- complemento-sequencia -->
## 2. Do candidato à decisão

Na saída, “Ana F.” e “Dra. Ana Ferreira” recebem `P001` embora as chaves normalizadas sejam diferentes. O que as reúne são as variantes declaradas no catálogo. Em D007, a menção aparece numa reunião da Liga Aurora. O assunto é compatível com D001, que menciona Ana Ferreira como fundadora da Liga. Isso favorece o vínculo. Se o acervo contivesse outra pessoa com a mesma abreviatura, seria preciso procurar evidência adicional, como função, local ou data.

A mesma busca sugere `L002` para “Santa Rita”. Em D005, a construção “no Teatro União em Santa Rita” usa o nome como lugar. Em D008, a expressão “O vapor Santa Rita chegou a Porto Claro” usa o mesmo nome para identificar uma embarcação. A tabela oferece a mesma proposta para a grafia, mas a leitura de cada ocorrência sustenta decisões diferentes.

| Campo | Exemplo para `Santa Rita` em D008 |
|---|---|
| forma original | Santa Rita |
| candidato automático | L002, lugar |
| evidência no texto | “O vapor Santa Rita chegou a Porto Claro” |
| interpretação | “vapor” indica que a menção designa uma embarcação |
| decisão | rejeitar o vínculo a L002 e manter a identidade da embarcação em aberto |
| confiança | alta para rejeitar L002 neste trecho |

Separar a rejeição de um candidato da identificação do referente permite documentar o que sabemos. A ficha permite que outra pessoa volte ao documento e reveja a decisão quando houver novas fontes.'''),
    md('''### U10-A03 — Atividade — ficha de vinculação

Para quatro menções, registre forma, candidato, contexto, evidência, decisão e grau de
confiança. Inclua D008 como `não vincular a L002`. **Dinâmica (25 minutos):** decisão
individual e adjudicação em trio. **Resposta:** escreva aqui.

## Passagem

O vínculo permite reunir as menções de Ana Ferreira, mas ainda não diz o que cada documento lhe atribui. No próximo capítulo, voltaremos a D001 para distinguir quem funda, o que é fundado e onde a ação ocorre.'''),
    ]
def relacoes():
    return [
    md('''# Relações, eventos e tabelas derivadas

Uma lista de nomes indica quem ou o que aparece num documento. Para estudar como pessoas e instituições agiram, precisamos identificar também a ação, os papéis e o alcance da alegação.

![Uma frase origina participantes, ação, tempo e evidência.](imagens/03_evento.svg)'''),
    md('''## 1. Do trecho aos participantes e papéis

No capítulo anterior, usamos o catálogo para propor que “Ana F.” e “Ana Ferreira” apontam para `P001`. Essa decisão ajuda a reunir ocorrências da mesma pessoa. Agora queremos fazer uma pergunta diferente: o que um documento atribui à pessoa identificada?

Em D001, lemos “Em 12 de março de 1901, Ana Ferreira fundou a Liga Aurora em Porto Claro”. Para representar a alegação de fundação, registramos Ana Ferreira como fundadora e a Liga Aurora como organização fundada. Os papéis vêm do verbo e da construção da frase. Uma busca por nomes encontraria também Porto Claro, mas o lugar situa a fundação e tem um papel diferente do da organização.

O código procura expressões que reconhecem quatro construções específicas. Na regra de fundação, `sujeito` e `objeto` são os nomes dos grupos que capturam os dois participantes ao redor de “fundou a”. Ao ler a tabela, procure D001 e confira quais detalhes da frase ficaram na linha. A demonstração conserva as formas textuais dos participantes. Uma tabela integrada ao catálogo também poderia guardar seus identificadores.'''),
    code('''import pandas as pd,re
docs=pd.read_csv("dados/documentos.csv")
regras=[("fundou",r"(?P<sujeito>Ana Ferreira) fundou a (?P<objeto>Liga Aurora)","fundacao"),("inaugurou",r"(?P<sujeito>Liga Aurora) inaugurou a (?P<objeto>Escola Livre)","inauguracao"),("ingressou",r"(?P<sujeito>Dora Silva).* ingressou na (?P<objeto>Liga Aurora)","ingresso"),("contratou",r"(?P<sujeito>Escola Livre) contratou (?P<objeto>Eva Lima)","contratacao")]
linhas=[]
for _,d in docs.iterrows():
    for nome,padrao,tipo in regras:
        m=re.search(padrao,d.texto)
        if m: linhas.append([d.id_documento,tipo,m["sujeito"],m["objeto"],d.ano,m.group(),"regra"])
eventos=pd.DataFrame(linhas,columns=["id_documento","tipo_evento","participante_1","participante_2","ano","evidencia_textual","metodo"])
display(eventos)'''),
    md('''<!-- complemento-sequencia -->
## 2. Ler a linha e reconhecer o que se perdeu

Na linha de D001, `tipo_evento` recebe `fundacao`, `participante_1` recebe “Ana Ferreira” e `participante_2` recebe “Liga Aurora”. Nesse tipo de evento, a ordem identifica quem fundou e o que foi fundado. O ano vem da coluna `ano` do documento, e a regra recorta “Ana Ferreira fundou a Liga Aurora”. O trecho original fornece informações adicionais, como dia, mês e local. Se a pesquisa exigisse datas completas ou uma análise espacial, seria necessário extrair esses campos e conferi-los no documento.

Uma relação descreve um vínculo que pode persistir, como a participação de uma pessoa numa associação. Um evento registra uma ocorrência situada, como a entrada dessa pessoa na associação. Uma entrada pode ser evidência de participação a partir de certo momento. Para afirmar que o vínculo continuava anos depois, precisaríamos de evidência sobre esse período.

### Como tratar uma alegação contestada

Compare D001 com a frase hipotética “O jornal negou que Ana Ferreira fundou a Liga Aurora”. O padrão consegue encontrar as mesmas palavras de D001 dentro da frase hipotética e produzir uma linha positiva. Uma representação adequada guardaria quem enunciou a negação, o trecho e o estatuto da alegação. A tabela atual conserva o documento, o ano, o recorte e o método. Voltar ao texto completo é o que permite detectar esse tipo de erro.'''),
    md('''### U10-A04 — Atividade — do trecho ao registro

Modele D003, D009 e D010. Para cada um, escolha relação/evento, papéis, tempo,
evidência e incerteza. Compare sua tabela à regra automática e explique uma perda.
**Dinâmica (30 minutos):** grupos de três; modelador, crítico e documentador.
**Resposta:** escreva aqui.

## Passagem

A linha de D001 pode ser conferida voltando ao trecho. Um caso conferido, porém, não diz quantas propostas o método acerta nem o que deixa passar. No próximo capítulo, vamos definir um critério de acerto e aplicá-lo a uma amostra anotada, começando pelas menções de que os eventos dependem.'''),
    ]
def avaliacao():
    return [
    md('''# Avaliação, validação humana e rede derivada

Uma regra pode produzir uma tabela legível e ainda atribuir a ação ao referente errado. Vamos definir o que conta como acerto, localizar um erro concreto e ver como ele poderia chegar a uma rede.

![Predições são comparadas ao ouro e os erros retornam ao texto.](imagens/04_avaliacao.svg)'''),
    md('''## 1. Definir o que conta como acerto

No capítulo anterior, voltamos a D001 para conferir uma linha de fundação. Para saber com que frequência um procedimento acerta ou erra, precisamos repetir essa conferência de maneira sistemática. Começamos com as menções, porque um erro de identidade pode afetar qualquer relação que use a entidade vinculada.

A anotação de referência registra decisões humanas para quatro documentos do corpus fictício. O código busca formas do catálogo nesses documentos. Cada proposta só conta como acerto se coincidir com a anotação em quatro campos: documento, forma da menção, identificador e tipo. Nesse exercício, não comparamos posições no texto. Se a mesma expressão aparecesse duas vezes no mesmo documento com o mesmo tipo e identificador, o uso de conjuntos reuniria as duas ocorrências em uma só. Uma avaliação por ocorrência precisaria guardar os limites de cada menção.

Imagine a proposta que vimos em D008: “Santa Rita” como lugar `L002`. Antes de ler a saída, compare-a com a anotação “Santa Rita”, tipo `OUTRO`, sem identificador. Pergunte se a proposta entra entre os acertos e se a anotação foi recuperada. As métricas a seguir medem esse tipo de correspondência; a lista de arestas vem de um conjunto ilustrativo de eventos selecionados separadamente.'''),
    code('''import pandas as pd,re
docs=pd.read_csv("dados/documentos.csv");aut=pd.read_csv("dados/autoridades.csv").fillna("");ouro=pd.read_csv("dados/anotacao_ouro.csv").fillna("")
formas=[]
for _,r in aut.iterrows():
    for f in [r.nome_canonico,*[x for x in r.variantes.split(";") if x]]: formas.append((f,r.id_entidade,r.tipo))
pred=[]
for _,d in docs[docs.id_documento.isin(ouro.id_documento.unique())].iterrows():
    for f,i,t in formas:
        if f in d.texto: pred.append((d.id_documento,f,i,t))
P=set(pred);G=set(map(tuple,ouro[["id_documento","mencao","id_entidade","tipo"]].to_records(index=False)))
vp=len(P&G);precisao=vp/len(P);revocacao=vp/len(G);f1=2*precisao*revocacao/(precisao+revocacao)
print(f"Precisão={precisao:.3f} | Revocação={revocacao:.3f} | F1={f1:.3f}")
print("Falsos positivos:",P-G);print("Falsos negativos:",G-P)'''),
    code('''# Rede somente com relações já validadas no exemplo
eventos=pd.DataFrame([["Ana Ferreira","Liga Aurora","fundacao"],["Liga Aurora","Escola Livre","inauguracao"],["Dora Silva","Liga Aurora","ingresso"],["Escola Livre","Eva Lima","contratacao"]],columns=["origem","destino","relacao"])
arestas=eventos.groupby(["origem","destino"]).size().reset_index(name="peso")
display(arestas)'''),
    md('''<!-- complemento-sequencia -->
## 2. Das métricas ao documento e à rede

A saída mostra 12 propostas e 12 registros de referência quando somamos os acertos aos erros de cada conjunto. Onze coincidem. A **precisão** divide os 11 acertos pelas 12 propostas e responde à pergunta “quanto do que saiu corresponde à referência?”. A **revocação** divide os mesmos 11 acertos pelos 12 registros de referência e pergunta “quanto do que esperávamos foi recuperado?”. Ambas resultam em 0,917 porque os denominadores coincidem nesta amostra. O **F1** é a média harmônica das duas medidas e também vale 0,917 neste caso. Essa pontuação descreve os quatro documentos avaliados sob o critério adotado.

Em D008, a proposta `L002/LUGAR` aparece como falso positivo, e a anotação sem identificador, de tipo `OUTRO`, aparece como falso negativo. São dois efeitos do mesmo engano: o sistema ofereceu uma classificação sem apoio no trecho e deixou de recuperar a classificação anotada. Uma regra sensível a “vapor” poderia impedir o vínculo a L002. Para recuperar também o registro de referência, ainda seria necessário preservar a menção e atribuir a ela o tipo esperado.

### Como o erro chegaria a uma rede

A tabela de arestas reúne quatro eventos ilustrativos. O par Ana Ferreira → Liga Aurora tem peso 1 porque há um evento de fundação para esse par na seleção. Se representássemos o evento de chegada de D008 e usássemos o vínculo errado, poderíamos desenhar uma aresta de uma cidade para Porto Claro e atribuir à cidade o papel da embarcação. Essa aresta é hipotética e a tabela exibida serve para mostrar a estrutura que receberia o erro. Na prática, conservar o documento e o trecho de cada evento permite revisar uma aresta antes de interpretá-la.'''),
    md('''### U10-A05 — Atividade — erro em cascata

Explique um falso positivo, um falso negativo e como cada um alteraria a rede. Proponha
uma correção e reavalie a mesma amostra. **Dinâmica (30 minutos):** duplas produzem uma
linha de auditoria por erro. **Resposta:** escreva aqui.

## Passagem

A oficina aplica esse percurso ao corpus do projeto: definir o esquema, ligar cada registro ao trecho, revisar uma amostra e decidir se a extração é adequada à pergunta. Leve para a oficina o critério de correspondência e o tipo de erro que teria maior impacto na sua análise.'''),
    ]
def oficina():return [md('''# Oficina — base estruturada derivada de textos

**Produto:** seção no mesmo relatório-notebook, não arquivo separado. Inclua esquema,
extração, validação e exemplos ligados às fontes, ou justifique a não adoção.

![A entrega liga texto, tabela, avaliação e interpretação.](imagens/05_entrega.svg)'''),md('''## Roteiro de 75 minutos

| Tempo | Ação | Evidência |
|---:|---|---|
| 0–15 | definir entidade/relação/evento | esquema |
| 15–30 | criar amostra anotada | ouro local |
| 30–48 | extrair e vincular | tabela rastreável |
| 48–60 | calcular e ler erros | métricas e casos |
| 60–68 | revisar regras | comparação antes/depois |
| 68–75 | integrar limites | conclusão |

### U10-A06 — Oficina — incremento do relatório-notebook

Trabalhe no próprio corpus; preserve texto original, identificadores, método e incerteza.
**Resposta:** inclua no mesmo relatório-notebook.

### U10-A07 — Revisão por pares — rastrear até a fonte

O colega escolhe três linhas e tenta chegar ao trecho original, questiona uma ligação e
um evento e propõe correção. Anexe parecer e decisão. **Dinâmica:** 20 minutos.

## Fechamento

Extração responsável produz alegações verificáveis. A Unidade 11 usará registros
temporais e espaciais sem esquecer como foram construídos.''')]
def materiais():
    nbs=(("Guia","00_guia_da_unidade.ipynb"),("NER","01_reconhecimento_de_entidades.ipynb"),("Vinculação","02_desambiguacao_e_vinculacao.ipynb"),("Relações e eventos","03_relacoes_eventos_e_tabelas.ipynb"),("Avaliação","04_avaliacao_validacao_e_rede.ipynb"),("Oficina","05_oficina_base_derivada_de_textos.ipynb"))
    (U/"README.md").write_text(f"# Unidade 10 — Extração estruturada de textos\n\n{tabela_links_colab('unidade_10',nbs)}\n\nExecute a preparação nos notebooks 00–04. A oficina atualiza o mesmo relatório-notebook. Dados inteiramente fictícios.\n",encoding="utf-8")
    (U/"referencias.md").write_text("""# Referências da Unidade 10

- JURAFSKY, Daniel; MARTIN, James H. *Speech and Language Processing*. 3. ed., rascunho. Capítulos de NER e extração de relações.
- EHRMANN, Maud et al. Named Entity Recognition and Classification in Historical Documents: A Survey. *ACM Computing Surveys*, 2023.
- VAN HOOLAND, Seth; VERBORGH, Ruben. *Linked Data for Libraries, Archives and Museums*. Facet, 2014.
- BRUNNER, Annelen; ENGEL, Juliane. Linking historical entities: entity linking in cultural heritage. Referência para desambiguação e autoridade.
- HOGAN, Aidan et al. Knowledge Graphs. *ACM Computing Surveys*, 2021. DOI: 10.1145/3447772.

As referências sustentam conceitos; os exemplos são sintéticos e baseados em regras transparentes.
""",encoding="utf-8")
    qs=["menção e entidade são iguais","dicionário reconhece novidades automaticamente","regex compreende significado","posição no texto favorece rastreabilidade","normalização prova identidade","identificador canônico reúne variantes","homônimo exige contexto","não resolvido é decisão válida","relação é sempre coocorrência","evento deve preservar tempo","negação exige tratamento","tabela deve guardar evidência","precisão usa extrações previstas","revocação usa menções de referência","F1 combina precisão e revocação","ouro é infalível","erro de NER pode afetar rede","centralidade corrige extração","validação humana permanece necessária","não adoção pode ser correta"]
    linhas=["# U10-A08 — Exercícios de múltipla escolha",""]
    for i,q in enumerate(qs,1): linhas += [f"## Questão {i}",q.capitalize()+"?  ","A) Sim, sempre.  B) Não necessariamente; depende da definição e do contexto.  C) Apenas com gráfico.  D) Apenas sem fontes.",""]
    (U/"exercicios_unidade_10_texto.md").write_text("\n".join(linhas),encoding="utf-8")
def gabs():
    p=U/"gabaritos";p.mkdir(parents=True,exist_ok=True)
    ids=[("U10-A01","00_guia"),("U10-A02","01_ner"),("U10-A03","02_vinculacao"),("U10-A04","03_relacoes"),("U10-A05","04_avaliacao"),("U10-A06","05_oficina"),("U10-A07","05_oficina"),("U10-A08","exercicios_multipla_escolha")]
    (p/"README.md").write_text("# Gabaritos da Unidade 10\n\n"+"\n".join(f"- {i}: `gabarito_{a}.md`" for i,a in ids)+"\n",encoding="utf-8")
    textos={"00_guia":"Menção é a cadeia ‘Ana F.’; P001 é a entidade proposta; ‘fundou’ é uma alegação que exige trecho e documento. Não se deve colapsar as três camadas.","01_ner":"A regra perde ‘médica Ana’ se a autoridade não contiver variante; ampliar para qualquer maiúscula gera falsos positivos. Registre posição, tipo, método e caso adversarial.","02_vinculacao":"Ana F. liga a P001 pela autoridade e contexto. Santa Rita em D008 não liga a L002 porque ‘vapor’ indica embarcação. A decisão correta pode ser não resolvido.","03_relacoes":"D003 é comunicação entre Bento e Ana; D009 contém saída e ingresso; D010 contém cooperação. Cada linha guarda papéis, ano, evidência e incerteza.","04_avaliacao":"D008 produz o erro instrutivo: igualdade de nome confundiria embarcação e lugar. O erro criaria nó ou aresta espúria; corrige-se com contexto e reavaliação da mesma amostra.","05_oficina":"Exemplo: extrair pessoas e instituições de cartas, anotar 30 trechos, comparar regra ao ouro, ler falsos negativos e publicar tabela com documento, trecho, método e confiança. O par revisa três linhas até a fonte.","exercicios_multipla_escolha":"Nas questões, desconfie de ‘sempre’, de automatismos e da ideia de ouro infalível. Resposta-modelo para a 17: sim, uma entidade perdida remove suas relações e altera medidas da rede; por isso o erro deve ser propagado e documentado."}
    for arq,txt in textos.items():
        associados=[i for i,a in ids if a==arq]; cab="\n".join(f"- {i}" for i in associados)
        (p/f"gabarito_{arq}.md").write_text(f"# Gabarito — {arq}\n\n**Atividades associadas:**\n{cab}\n\n## Exemplo de resolução\n\n{txt}\n",encoding="utf-8")
def revisores():
    p=U/"revisores";p.mkdir(parents=True,exist_ok=True);(p/"README.md").write_text("# Revisores da Unidade 10\n\nExecute seis pareceres.\n",encoding="utf-8")
    for i,t in enumerate(["nível acadêmico","didática","alinhamento","humanidades digitais","referências","técnica e acessibilidade"],1):(p/f"{i:02d}_{t.replace(' ','_')}.md").write_text(f"# Revisor — {t}\n\nAvalie evidências, rastreabilidade, erros e correções verificáveis.\n",encoding="utf-8")
    (p/"matriz_de_avaliacao.md").write_text("# Matriz\n\nAvalie conceito, execução, casos, ética e integração.\n",encoding="utf-8");(p/"modelo_de_parecer.md").write_text("# Parecer\n\n## Evidências\n\n## Correções\n",encoding="utf-8")
def main():
    for p in [U,D,U/"imagens"]:p.mkdir(parents=True,exist_ok=True)
    dados(); imgs=[("00_percurso_extracao.svg","Do texto à alegação",["Texto","Menção","Entidade","Validação"],"Toda linha retorna à fonte."),("01_metodos_ner.svg","Três caminhos",["Regras","Dicionários","Modelos","Erros"],"Cobertura e transparência variam."),("02_vinculacao.svg","Vincular com contexto",["Variantes","Candidatos","Contexto","ID"],"Não resolvido é válido."),("03_evento.svg","Representar uma ação",["Sujeito","Ação","Objeto","Evidência"],"Uma frase não é fato automático."),("04_avaliacao.svg","Avaliar e reler",["Predição","Ouro","Erros","Revisão"],"Métricas levam aos casos."),("05_entrega.svg","Extração auditável",["Esquema","Tabela","Avaliação","Limites"],"O projeto preserva rastreabilidade.")]
    for x in imgs:svg(*x)
    salvar("00_guia_da_unidade.ipynb",guia());salvar("01_reconhecimento_de_entidades.ipynb",ner());salvar("02_desambiguacao_e_vinculacao.ipynb",vinculo());salvar("03_relacoes_eventos_e_tabelas.ipynb",relacoes());salvar("04_avaliacao_validacao_e_rede.ipynb",avaliacao());salvar("05_oficina_base_derivada_de_textos.ipynb",oficina(),False)
    materiais();gabs();revisores();(U/"imagens"/"README.md").write_text("# Ilustrações\n\nSVGs autorais e acessíveis.\n",encoding="utf-8");(RAIZ/"notes"/"plano_unidade_10.md").write_text("# Plano — Unidade 10\n\nPercorrer menções, vinculação, relações, eventos, avaliação, rede e incremento cumulativo com rastreabilidade.\n",encoding="utf-8")
if __name__=="__main__":main()
