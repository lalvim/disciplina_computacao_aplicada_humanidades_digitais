"""Constrói a Unidade 8 — regressão, classificação e análise dos erros."""

from __future__ import annotations

import csv
import json
import random
from pathlib import Path
from textwrap import dedent
from uuid import NAMESPACE_URL, uuid5

from apoio_ilustracoes import diagrama_revisado

from apoio_colab import adicionar_link_na_abertura, preparacao_colab, tabela_links_colab
from apoio_leitura import inserir_leitura


RAIZ = Path(__file__).resolve().parents[1]
UNIDADE = RAIZ / "unidade_08"
DADOS = UNIDADE / "dados"


def md(texto: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": dedent(texto).strip().splitlines(keepends=True)}


def code(texto: str) -> dict:
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": dedent(texto).strip().splitlines(keepends=True)}


LEITURAS = {
    0: (
        "O que queremos medir em casos novos?",
        "Recupere a ficha da Unidade 7. Para uma taxa, prepare-se para ler a distância "
        "entre o número observado e a estimativa. Para a classe, defina quem recebe "
        "cada rótulo e que falhas importam. Os dois percursos reservam casos antes das escolhas.",
    ),
    1: (
        "O desacordo conta algo sobre a tarefa",
        "Uma notícia que menciona o tema de passagem pode ser relevante para um anotador e "
        "irrelevante para outro. A divergência ajuda a identificar onde a definição precisa de uma "
        "regra operacional. Para interpretá-la, leia os trechos e as instruções usadas pelas duas "
        "pessoas.",
        "Nesta base, o acordo bruto é 84,4% e o kappa é 0,690. O primeiro mede a fração de "
        "julgamentos iguais, e o segundo desconta o acordo esperado pelas frequências marginais "
        "das categorias. A lista de divergências indica onde revisar a regra. A categoria "
        "adjudicada servirá de referência ao separar treino e teste.",
    ),
    2: (
        "Reserve uma pergunta para o teste",
        "O treino pode orientar vocabulário, parâmetros e escolhas de modelo. O teste guarda casos "
        "para uma avaliação posterior. Uma linha de base simples diz o que obteríamos com pouca "
        "informação e indica a utilidade potencial de um modelo mais complexo.",
        "A divisão tem 120 documentos no treino e 40 no teste, ambos com proporções iguais das "
        "classes. A linha de base acerta metade do teste e tem revocação zero para a classe "
        "relevante. Isso acontece quando ela escolhe sempre a outra classe. O próximo capítulo "
        "avalia quais erros os modelos produzem mesmo quando a acurácia parece semelhante.",
    ),
    3: (
        "Compare erros pelo uso pretendido",
        "Se o sistema serve para encaminhar textos à leitura humana, perder um texto relevante "
        "pode custar mais que encaminhar um a mais. Precisão mede a qualidade dos encaminhamentos; "
        "revocação mede a cobertura dos documentos relevantes. O trade-off deve ser examinado "
        "junto com exemplos de cada erro.\n\n"
        "Se 10 de 20 documentos de um período forem relevantes, revocação de 0,1 significa "
        "recuperar um deles; 0,9 significa recuperar nove de dez. Para decidir qual falha mais "
        "importa, leia ao menos um documento perdido no primeiro período e veja se a regra de "
        "anotação continua aplicável.",
        "Logística e árvore têm acurácia de 0,475. A árvore recupera metade dos relevantes, e a "
        "logística, um décimo. Na auditoria por período, o grupo de 1890–1899 tem revocação de 0,1 "
        "e o de 1900–1909, 0,9 para o modelo examinado. A diferença orienta a leitura de casos. "
        "Agora podemos testar se uma representação direta dos textos altera o padrão.",
    ),
    4: (
        "Aprender pistas a partir do texto",
        "O TF-IDF converte termos em variáveis e deixa o modelo combinar essas pistas. O "
        "vocabulário precisa ser aprendido no treino, porque palavras do teste fazem parte do "
        "material reservado. Uma pista útil para classificação ainda precisa ser lida em contexto "
        "antes de virar interpretação sobre o corpus.",
        "O pipeline alcança acurácia de 0,95 e F1 de 0,947. Na tabela de coeficientes, “serviço "
        "sanitário” favorece a classe relevante. Essa associação é plausível neste conjunto "
        "fictício, mas pode mudar quando mudam os gêneros ou o vocabulário. Inspecione os casos "
        "errados antes de decidir na oficina se a triagem oferece ganho suficiente sobre a linha "
        "de base.",
    ),
    5: (
        "Escolha uma linha de base compatível com a pergunta",
        "Uma taxa pode ser comparada com a média do treino. Uma classe pode ser comparada "
        "com a regra da maioria. Mostre os casos que explicam o que a métrica resume.",
    ),
}


def salvar(nome: str, celulas: list[dict], dados: bool = True) -> None:
    publicadas = [adicionar_link_na_abertura(celulas[0], UNIDADE.name, nome)]
    if dados:
        publicadas.append(code(preparacao_colab(UNIDADE.name, (("sklearn", "scikit-learn>=1.5,<2"),))))
    publicadas.extend(celulas[1:])
    if nome not in {"01_regressao_linear_e_diagnostico.ipynb", "02_avaliacao_municipal.ipynb"}:
        inserir_leitura(publicadas, *LEITURAS[int(nome[:2])])
    for indice, celula in enumerate(publicadas):
        celula["id"] = uuid5(NAMESPACE_URL, f"{UNIDADE.name}/{nome}/{indice}").hex[:12]
    doc = {"cells": publicadas, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3"}}, "nbformat": 4, "nbformat_minor": 5}
    (UNIDADE / nome).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def criar_dados() -> None:
    DADOS.mkdir(parents=True, exist_ok=True)
    rng = random.Random(20261023)
    positivos = [
        "campanha de vacinação amplia atendimento nos bairros",
        "hospital debate prevenção e cuidado coletivo",
        "boletim registra casos de febre e medidas sanitárias",
        "conselho discute acesso à saúde e novos postos",
        "médicos orientam famílias sobre higiene e prevenção",
    ]
    negativos = [
        "companhia anuncia espetáculo de teatro no centro",
        "biblioteca recebe coleção de romances e periódicos",
        "associação promove concerto e exposição de pintura",
        "jornal comenta eleição e reunião do conselho municipal",
        "escola organiza festa literária e concurso de poesia",
    ]
    ambiguos = [
        "teatro beneficente arrecada recursos para o hospital",
        "conselho debate orçamento da biblioteca e do posto de saúde",
        "jornal publica anúncio de remédio ao lado da programação cultural",
        "escola recebe palestra sobre higiene durante festa comunitária",
    ]
    linhas = []
    for i in range(160):
        periodo = "1890–1899" if i < 80 else "1900–1909"
        origem = "Capital" if i % 3 else "Interior"
        alvo = "relevante" if i % 2 == 0 else "não relevante"
        texto = rng.choice(positivos if alvo == "relevante" else negativos)
        if i % 11 == 0:
            texto = rng.choice(ambiguos)
        # Vocabulário de época correlacionado ao alvo cria oportunidade para auditar grupos.
        if periodo == "1890–1899" and alvo == "relevante":
            texto += " salubridade pública"
        if periodo == "1900–1909" and alvo == "relevante":
            texto += " serviço sanitário"
        texto += f" registro {i+1}"
        linhas.append([f"D{i+1:03d}", periodo, origem, texto, alvo])
    with (DADOS / "documentos_classificacao.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["id_documento", "periodo", "origem", "texto", "classe_alvo"]); w.writerows(linhas)

    anotacoes = []
    for i, linha in enumerate(linhas[:32]):
        ouro = linha[-1]
        a = ouro if i not in {5, 18, 27} else ("não relevante" if ouro == "relevante" else "relevante")
        b = ouro if i not in {3, 18, 22, 30} else ("não relevante" if ouro == "relevante" else "relevante")
        anotacoes.append([linha[0], linha[3], a, b, ouro])
    with (DADOS / "amostra_anotacao.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["id_documento", "texto", "anotador_a", "anotador_b", "decisao_adjudicada"]); w.writerows(anotacoes)

    dicionario = [
        ["id_documento", "nominal", "identificador fictício"], ["periodo", "ordinal", "grupo temporal"],
        ["origem", "nominal", "grupo de origem"], ["texto", "texto", "excerto sintético"],
        ["classe_alvo", "binária", "relevância temática adjudicada"],
    ]
    with (DADOS / "dicionario_dados.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["variavel", "tipo", "descricao"]); w.writerows(dicionario)
    prov = {"natureza": "dados inteiramente fictícios", "semente": 20261023, "finalidade": "classificação textual supervisionada", "limite": "os textos não são fontes históricas e as métricas não descrevem sistemas reais", "alerta": "padrões de vocabulário por período foram inseridos deliberadamente para auditoria"}
    (DADOS / "proveniencia.json").write_text(json.dumps(prov, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def svg(nome: str, titulo: str, desc: str, etapas: list[str], rodape: str) -> None:
    if diagrama_revisado(UNIDADE / "imagens" / nome):
        return
    n = len(etapas); largura = 1000; w = 190 if n >= 4 else 245; gap = (largura - 80 - n*w) / max(1, n-1); itens = []
    for i, etapa in enumerate(etapas):
        x = 40 + i*(w+gap); linhas = etapa.split("|")
        itens.append(f'<rect x="{x:.0f}" y="82" width="{w}" height="118" rx="14" fill="#f4f0e6" stroke="#294c60" stroke-width="2"/>')
        for j, linha in enumerate(linhas): itens.append(f'<text x="{x+w/2:.0f}" y="{130+j*24}" text-anchor="middle" font-size="17" fill="#172b35">{linha}</text>')
        if i<n-1: itens.append(f'<path d="M{x+w+6:.0f} 141 H{x+w+gap-8:.0f}" stroke="#a44a3f" stroke-width="3" marker-end="url(#a)"/>')
    conteudo = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="285" viewBox="0 0 1000 285" role="img" aria-labelledby="title desc"><title id="title">{titulo}</title><desc id="desc">{desc}</desc><defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#a44a3f"/></marker></defs><rect width="100%" height="100%" fill="#fffdf8"/><text x="500" y="40" text-anchor="middle" font-size="25" font-weight="bold" fill="#172b35">{titulo}</text>{''.join(itens)}<text x="500" y="250" text-anchor="middle" font-size="16" fill="#46565e">{rodape}</text></svg>'''
    (UNIDADE / "imagens" / nome).write_text(conteudo, encoding="utf-8")


def guia() -> list[dict]:
    return [md('''
    # Unidade 8 — Guia de estudo
    ## Como ajustar modelos e avaliar seus erros em casos novos?

    Na [Unidade 7](../unidade_07/README.md), você definiu a resposta, as entradas e os erros relevantes. Vamos aplicar essa ficha a duas perguntas na [base de municípios fictícios](../unidade_07/dados/municipios_culturais.csv): estimar a taxa de equipamentos e classificar a presença de biblioteca. Em seguida, vamos aplicar o protocolo a excertos de um acervo, onde a produção dos rótulos também faz parte do trabalho.

    ![Na trilha textual, o percurso liga categoria, anotação, separação dos dados, modelo e auditoria.](imagens/00_percurso_classificacao.svg)
    '''), md('''
    ## Percurso e produtos

    1. [Regressão linear e diagnóstico](01_regressao_linear_e_diagnostico.ipynb). Leia a reta, as comparações condicionadas, a interação e os resíduos.
    2. [Teste municipal](02_avaliacao_municipal.ipynb). Separe treino, validação e teste e compare regressão e classificação com linhas de base.
    3. [Anotação](01_categorias_anotacao_e_concordancia.ipynb), [teste textual](02_treinamento_teste_e_linha_de_base.ipynb), [modelos e erros](03_modelos_metricas_e_erros.ipynb) e [classificação textual](04_classificacao_textual_tfidf_e_embeddings.ipynb). Veja como a definição da relevância, a representação e a partição mudam o que as métricas podem dizer.
    4. [Oficina](05_oficina_classificacao.ipynb). Documente um protótipo de regressão ou de classificação no projeto.

    Os documentos que vamos consultar na terceira etapa são simulados. Cada linha representa um excerto. Consulte os [dados](dados/documentos_classificacao.csv), o [dicionário](dados/dicionario_dados.csv) e a [proveniência](dados/proveniencia.json).
    '''), code('''
    import json
    import pandas as pd
    dados = pd.read_csv("dados/documentos_classificacao.csv")
    dicionario = pd.read_csv("dados/dicionario_dados.csv")
    proveniencia = json.loads(open("dados/proveniencia.json", encoding="utf-8").read())
    print(proveniencia["natureza"], "—", len(dados), "documentos")
    display(dicionario)
    dados.head(3)
    '''), md('''
    ### U08-A01 — Discussão em duplas — categoria ou descoberta?

    **Dinâmica (15 minutos):** compare “documento relevante para saúde pública” e
    “documento que contém a palavra hospital”. Para cada formulação, indique unidade,
    regra, caso limítrofe, custo de falso positivo e custo de falso negativo. Escolha
    qual requer anotação interpretativa e justifique.

    **Resposta:** escreva aqui.

    ## Passagem

    Comece pelo [ajuste municipal de regressão linear](01_regressao_linear_e_diagnostico.ipynb). O caso de relevância será retomado quando chegarmos à anotação de documentos.
    ''')]


def ler_municipios() -> dict:
    return code("""
    from pathlib import Path
    import numpy as np
    import pandas as pd

    pasta = Path("../unidade_07/dados")
    if not pasta.is_dir():
        pasta = Path("unidade_07/dados")
    dados = pd.read_csv(pasta / "municipios_culturais.csv")
    campos = ["renda_pc", "urbanizacao_pct", "escolaridade_media_anos", "distancia_capital_km"]
    """)


def regressao_diagnostico() -> list[dict]:
    return [
        md("""
        # Regressão linear — estimar uma taxa e examinar o ajuste

        Na [Unidade 7](../unidade_07/README.md), uma taxa pedia uma resposta numérica. Vamos retomar a [base municipal fictícia](../unidade_07/dados/municipios_culturais.csv). Cada linha é um dos 150 municípios simulados. Queremos estimar os equipamentos culturais por 100 mil habitantes usando renda mensal per capita. A [proveniência](../unidade_07/dados/proveniencia.json) explica a simulação e o caso atípico construído para o diagnóstico. Os valores servem para praticar a análise.

        ## Uma reta para duas variáveis

        A regressão linear simples ajusta uma reta. O intercepto é a estimativa para renda zero, fora da faixa observada aqui. A inclinação diz quanto a taxa prevista varia por unidade monetária. Os mínimos quadrados escolhem os coeficientes pela menor soma dos quadrados das diferenças entre valores observados e previstos. Chamamos cada diferença de **resíduo**, com sinal positivo quando o valor observado supera o previsto.

        Ajustaremos os modelos desta atividade aos 150 casos para interpretar coeficientes e diagnosticar o ajuste. No notebook seguinte, outros ajustes serão feitos em dados de treino e examinados em municípios reservados.
        """),
        ler_municipios(),
        code("""
        y = dados["equipamentos_culturais_100mil"].to_numpy()

        def ajustar_linear(preditores, resposta):
            matriz = np.column_stack([np.ones(len(resposta)), preditores])
            beta = np.linalg.lstsq(matriz, resposta, rcond=None)[0]
            previsto = matriz @ beta
            return beta, previsto

        def diagnosticar(observado, previsto):
            residuos = observado - previsto
            sse = np.sum(residuos ** 2)
            sst = np.sum((observado - observado.mean()) ** 2)
            return {
                "r2": 1 - sse / sst,
                "rmse": np.sqrt(np.mean(residuos ** 2)),
                "mae": np.mean(np.abs(residuos)),
            }

        beta, previstos = ajustar_linear(dados[["renda_pc"]], y)
        print(f"Intercepto: {beta[0]:.4f} | Inclinação: {beta[1]:.6f}")
        print(f"Contraste para +500 de renda: {500 * beta[1]:.2f}")
        print({nome: round(float(valor), 3) for nome, valor in diagnosticar(y, previstos).items()})

        i = dados.index[dados["id_municipio"].eq("M150")][0]
        print(f"M150: observado = {y[i]:.2f}; previsto = {previstos[i]:.3f}; "
              f"resíduo = {y[i] - previstos[i]:.3f}")
        """),
        md("""
        Para comparar rendas separadas por 500 unidades monetárias, a reta estima uma diferença de 0,70 equipamento por 100 mil habitantes. O R² de 0,412 mede a redução do erro quadrático em relação a prever a média, nestes mesmos casos. O RMSE fica na unidade da resposta e dá maior peso aos resíduos grandes. M150 ficou cerca de 3,18 equipamentos por 100 mil acima do previsto.

        ## Acrescente outras condições e volte aos perfis

        Num modelo múltiplo, cada coeficiente numérico descreve a comparação mantendo os demais termos fixos. Chamamos isso de **controle estatístico**. Para representar cinco regiões, criamos quatro indicadores. O Centro-Oeste fica como **categoria de referência**. Todas as regiões continuam presentes na base, e o coeficiente de Sul compara Sul com Centro-Oeste quando os valores numéricos são iguais.

        A célula seguinte compara os modelos e cria um modelo separado para investigar interação entre urbanização e escolaridade. Subtraímos a média de cada variável e incluímos o produto das duas. Assim a inclinação associada à urbanização depende da escolaridade. Confira se os perfis escolhidos são plausíveis antes de interpretar comparações condicionadas.
        """),
        code("""
        campos = ["renda_pc", "urbanizacao_pct", "escolaridade_media_anos",
                  "distancia_capital_km"]
        X = dados[campos]

        beta_num, previsto_num = ajustar_linear(X, y)
        regioes = pd.get_dummies(dados["regiao"], dtype=float).drop(columns="Centro-Oeste")
        X_reg = pd.concat([X, regioes], axis=1)
        beta_reg, previsto_reg = ajustar_linear(X_reg, y)

        for nome, coef, ajuste in (
            ("simples", beta, previstos),
            ("múltiplo", beta_num, previsto_num),
            ("com região", beta_reg, previsto_reg),
        ):
            medidas = diagnosticar(y, ajuste)
            print(nome, f"+500: {500 * coef[1]:.2f}", f"R²: {medidas['r2']:.3f}",
                  f"RMSE: {medidas['rmse']:.3f}")
        print(f"Sul em relação ao Centro-Oeste: {beta_reg[X_reg.columns.get_loc('Sul') + 1]:.3f}")

        perfis = pd.DataFrame([[1500, 60, 9, 250], [2200, 85, 11, 250]], columns=campos)
        perfis = perfis.reindex(columns=X_reg.columns, fill_value=0)
        print("Perfis do Centro-Oeste:", (beta_reg[0] + perfis @ beta_reg[1:]).round(2).tolist())

        media_esc = X["escolaridade_media_anos"].mean()
        u = X["urbanizacao_pct"] - X["urbanizacao_pct"].mean()
        s = X["escolaridade_media_anos"] - media_esc
        fatores = pd.DataFrame({"urbanização": u, "escolaridade": s, "interação": u * s})
        b_inter, prev_inter = ajustar_linear(fatores, y)
        for anos in (8, 12):
            contraste = 10 * (b_inter[1] + b_inter[3] * (anos - media_esc))
            print(f"+10 pontos de urbanização, com {anos} anos de escolaridade: {contraste:.3f}")
        print(f"M150 no modelo com interação: {prev_inter[i]:.3f}; resíduo: {y[i] - prev_inter[i]:.3f}")
        matriz_inter = np.column_stack([np.ones(len(y)), fatores])
        q, _ = np.linalg.qr(matriz_inter)
        print(f"Alavancagem de M150: {np.sum(q[i] ** 2):.3f}")

        sem_m150 = dados["id_municipio"].ne("M150")
        b_sem, prev_sem = ajustar_linear(fatores.loc[sem_m150], y[sem_m150])
        for observado, ajuste in ((y, prev_inter), (y[sem_m150], prev_inter[sem_m150]),
                                   (y[sem_m150], prev_sem)):
            print({nome: round(float(valor), 4) for nome, valor in diagnosticar(observado, ajuste).items()})
        print("Mudança média absoluta:", round(np.mean(np.abs(prev_inter[sem_m150] - prev_sem)), 4))
        """),
        md("""
        A comparação por 500 unidades de renda passa de 0,70 na reta simples a 0,57 no múltiplo numérico e a 0,43 com região. Essas estimativas comparam perfis sob condições diferentes. No modelo com interação, acrescentar 10 pontos percentuais de urbanização está associado a aproximadamente 0,13 equipamento por 100 mil quando a escolaridade é de 8 anos e 0,26 quando é de 12.

        ## Relacione alavancagem, resíduo e influência

        A **alavancagem** descreve quão incomum é o perfil de preditores para este ajuste. Um resíduo grande descreve discrepância na resposta. M150 tem resíduo de 4,043 no modelo com interação e alavancagem de 0,012, abaixo da média de 4/150. Para avaliar sua influência, compare os ajustes com e sem o caso **nos mesmos 149 municípios**. O RMSE passa de 0,5487 para 0,5475. A diferença pequena ajuda a entender o efeito da exclusão na base compartilhada.

        ### U08-A09 — Interprete sem atribuir uma causa

        Por que o coeficiente de renda mudou ao incluir outras características? Qual comparação sustenta a leitura da sensibilidade a M150? Escreva uma afirmação para a taxa estimada e uma frase dizendo que evidência seria necessária para estimar um efeito de política cultural. [Resposta comentada](gabaritos/gabarito_avaliacao_municipal.md#regressão-e-diagnóstico).

        O [teste municipal](02_avaliacao_municipal.ipynb) retoma a taxa, acrescenta a classe de biblioteca e mede erros em casos reservados.
        """),
    ]


def avaliacao_municipal() -> list[dict]:
    return [
        md("""
        # Teste municipal — comparar os erros de regressão e classificação

        O [notebook de regressão](01_regressao_linear_e_diagnostico.ipynb) diagnosticou um ajuste na própria base. Agora queremos saber como os procedimentos se saem em casos novos. Vamos usar os mesmos municípios em cada partição para as duas tarefas. A regressão prevê a taxa de equipamentos por 100 mil habitantes. A classificação prevê se o cadastro registra biblioteca.

        ## Defina o que cada partição pode ensinar

        Use **treino** para aprender parâmetros do modelo e das transformações, **validação** para escolher uma configuração ou um limiar e **teste** para avaliar o procedimento fixado. Na validação cruzada, repetimos as divisões dentro do conjunto de desenvolvimento. Se a aplicação for em uma região ou período novo, uma divisão por grupo ou período pode fazer mais sentido que uma divisão aleatória. Registros da mesma fonte devem ficar juntos quando se quer avaliar a transferência para fontes novas.

        Neste exercício, os municípios são distintos e simulados. Estratificamos pela classe de biblioteca para manter as duas classes representadas, com 90 casos para treino, 30 para validação e 30 para teste. O teste fica reservado durante as escolhas. Como linha de base, comparamos a regressão com a média do treino e a classificação com a classe mais frequente do treino.
        """),
        ler_municipios(),
        code("""
        from sklearn.dummy import DummyClassifier, DummyRegressor
        from sklearn.linear_model import LinearRegression, LogisticRegression
        from sklearn.metrics import confusion_matrix, mean_absolute_error, mean_squared_error
        from sklearn.model_selection import train_test_split
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        desenvolvimento, teste_m = train_test_split(
            dados, test_size=30, random_state=42, stratify=dados["biblioteca_publica"]
        )
        treino_m, validacao_m = train_test_split(
            desenvolvimento, test_size=30, random_state=43,
            stratify=desenvolvimento["biblioteca_publica"],
        )
        alvo_taxa = "equipamentos_culturais_100mil"
        alvo_classe = "biblioteca_publica"
        """),
        md("""
        ## Olhe primeiro os erros da resposta numérica

        A regressão múltipla foi especificada antes de consultar o teste. Calcule o **MAE**, a média dos erros absolutos, e o **RMSE**, que dá maior peso aos desvios grandes. As duas medidas ficam em equipamentos por 100 mil habitantes. Para examinar o sentido do erro, volte à diferença entre observado e previsto.
        """),
        code("""
        regressores = {"média do treino": DummyRegressor(), "linear múltipla": LinearRegression()}
        for nome, modelo in regressores.items():
            modelo.fit(treino_m[campos], treino_m[alvo_taxa])
            estimado = modelo.predict(teste_m[campos])
            real = teste_m[alvo_taxa]
            print(nome, f"MAE: {mean_absolute_error(real, estimado):.3f}",
                  f"RMSE: {np.sqrt(mean_squared_error(real, estimado)):.3f}")

        estimado = regressores["linear múltipla"].predict(teste_m[campos])
        erros_taxa = teste_m.assign(estimado=estimado, erro=real - estimado)
        print(erros_taxa.loc[erros_taxa["erro"].abs().nlargest(2).index,
                             ["id_municipio", alvo_taxa, "estimado", "erro"]].round(3))
        """),
        md("""
        No teste, a regressão tem MAE de 0,382 e a média do treino, 0,599. O modelo subestima M055 em 1,133 e superestima M131 em 0,948 equipamento por 100 mil. Uma aplicação real precisaria verificar se discrepâncias desse tipo se concentram em certos grupos ou tipos de cadastro.

        ## Ajuste probabilidades e escolha uma decisão

        Para a presença de biblioteca, a **regressão logística** estima a probabilidade de *sim*. A chance é a razão entre a probabilidade de *sim* e a de *não*. O **logito** é o logaritmo dessa razão. O modelo combina os preditores no logito e transforma o resultado em probabilidade. Por exemplo, uma probabilidade de 0,75 corresponde a uma chance de 3 para 1. A classe atribuída depende do limiar.

        A padronização aprende as médias e os desvios no treino, dentro do pipeline. Incluir a própria presença de biblioteca ou calcular a padronização a partir de todos os municípios causaria vazamento. Para ilustrar uma decisão de triagem, perder um *sim* custa duas unidades e encaminhar um *não*, uma. Escolha o limiar pela validação. Depois compare os erros no teste.
        """),
        code("""
        classificador = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
        classificador.fit(treino_m[campos], treino_m[alvo_classe])
        posicao_sim = list(classificador.classes_).index("sim")

        def probabilidade_sim(base):
            return classificador.predict_proba(base[campos])[:, posicao_sim]

        def contagens(observado, decidido):
            matriz = confusion_matrix(observado, decidido, labels=[False, True])
            return tuple(int(valor) for valor in matriz.ravel())

        prob_val = probabilidade_sim(validacao_m)
        custos = {}
        for corte in (0.35, 0.50, 0.65):
            _, fp, fn, _ = contagens(validacao_m[alvo_classe].eq("sim"), prob_val >= corte)
            custos[corte] = fp + 2 * fn
        limiar = min(custos, key=custos.get)
        print("Custos na validação:", custos, "| Limiar:", limiar)

        padrao = DummyClassifier(strategy="most_frequent").fit(treino_m[campos], treino_m[alvo_classe])
        real_classe = teste_m[alvo_classe].eq("sim")
        prob_teste = probabilidade_sim(teste_m)
        print("Maioria no teste:", contagens(real_classe, padrao.predict(teste_m[campos]) == "sim"))
        print("Logística no teste:", contagens(real_classe, prob_teste >= limiar))
        erros_classe = teste_m.assign(probabilidade=prob_teste, classe=(prob_teste >= limiar))
        print(erros_classe.loc[erros_classe["classe"].ne(real_classe),
                               ["id_municipio", alvo_classe, "probabilidade"]].round(3))
        """),
        md("""
        O limiar escolhido na validação é 0,35. No teste, a linha de base e a logística acertam 20 de 30. A logística evita um falso positivo e perde um município com biblioteca. Pelos custos escolhidos, a linha de base custa 10 e a logística, 11. Um empate em acurácia pode esconder uma mudança importante na prática.

        ## Confira as probabilidades e a explicação de um caso

        A **calibração** compara a média das probabilidades estimadas com a frequência observada em grupos de casos semelhantes. Com apenas 30 registros, a tabela por faixas serve para levantar dúvidas. Para examinar uma decisão específica, podemos reconstruir a previsão de M093. O modelo somou o intercepto às contribuições de cada entrada padronizada. A soma explica a saída do modelo. A presença efetiva de biblioteca depende de evidência sobre o município e sobre seu registro.
        """),
        code("""
        avaliacao = pd.DataFrame({"observado": real_classe.astype(int), "probabilidade": prob_teste})
        avaliacao["faixa"] = pd.qcut(avaliacao["probabilidade"], 3)
        display(avaliacao.groupby("faixa", observed=True).agg(
            n=("observado", "size"),
            proporcao_sim=("observado", "mean"),
            probabilidade_media=("probabilidade", "mean"),
        ).round(3))

        caso = teste_m.loc[teste_m["id_municipio"].eq("M093"), campos]
        valores = classificador.named_steps["standardscaler"].transform(caso)[0]
        modelo = classificador.named_steps["logisticregression"]
        parcelas = pd.Series(valores * modelo.coef_[0], index=campos)
        display(parcelas.rename("contribuição ao logito").to_frame().round(3))
        print(f"Logito: {modelo.intercept_[0] + parcelas.sum():.3f}")
        print(f"Probabilidade de sim: {probabilidade_sim(caso)[0]:.3f}")
        """),
        md("""
        ### U08-A10 — Explique a decisão com as duas tabelas de erro

        Compare o ganho numérico e a classificação com suas linhas de base. Se a equipe quiser mudar o custo do falso negativo, em que conjunto deve escolher o limiar? Explique por que o caso M093, com probabilidade perto de 0,097, pede uma inspeção do registro. [Resposta comentada](gabaritos/gabarito_avaliacao_municipal.md#teste-e-decisão).

        Para transferir o protocolo a textos, examine primeiro [como a classe é anotada](01_categorias_anotacao_e_concordancia.ipynb).
        """),
    ]


def anotacao() -> list[dict]:
    return [md('''
    # Categorias, anotação e concordância

    Um guia de anotação converte o conceito em decisões observáveis. Deve incluir
    definição, inclusões, exclusões, casos limítrofes, unidade de contexto e processo de
    adjudicação. Concordância mede consistência; não prova validade do construto.

    ![Duas pessoas aplicam de forma independente o mesmo guia aos mesmos documentos. A comparação localiza desacordos que orientam a adjudicação.](imagens/01_anotacao.svg)
    '''), md('''
    ## 1. Guia mínimo do exemplo

    **Relevante:** o excerto trata saúde, doença, prevenção, cuidado ou instituição
    sanitária como assunto, não como menção lateral. **Não relevante:** saúde aparece
    apenas em anúncio ou contexto secundário. Leia o excerto inteiro. Discordâncias são
    justificadas e adjudicadas sem apagar os rótulos originais.
    '''), code('''
    import pandas as pd
    from sklearn.metrics import cohen_kappa_score, confusion_matrix
    anotacoes = pd.read_csv("dados/amostra_anotacao.csv")
    acordo = (anotacoes["anotador_a"] == anotacoes["anotador_b"]).mean()
    kappa = cohen_kappa_score(anotacoes["anotador_a"], anotacoes["anotador_b"])
    print(f"Acordo bruto: {acordo:.1%} | Kappa de Cohen: {kappa:.3f}")
    discordancias = anotacoes[anotacoes["anotador_a"] != anotacoes["anotador_b"]]
    display(discordancias)
    '''), md('''
    O acordo bruto conta coincidências; kappa desconta a concordância esperada pelas
    distribuições marginais. Um valor não resolve discordâncias: releia os casos e
    revise o guia. O exemplo usa duas pessoas e categorias nominais; outros desenhos
    exigem outras medidas.

    ### U08-A02 — Atividade integrada — revisar o guia pelos desacordos

    **Dinâmica (30 minutos):** grupos de três leem as discordâncias. Duas pessoas
    aplicam o guia independentemente; a terceira registra justificativas e conduz a
    adjudicação. Proponham uma alteração precisa no guia e digam qual novo caso a testa.

    **Resposta:** registre regra anterior, caso, decisão e regra revisada.

    ## Passagem

    Com rótulos documentados, ainda não podemos avaliar o modelo nos mesmos exemplos
    usados para ajustá-lo. A próxima etapa separa aprendizagem e teste.
    ''')]


def treino_teste() -> list[dict]:
    return [md('''
    # Treinamento, teste e linha de base

    O conjunto de treinamento ensina parâmetros; o teste estima desempenho em casos
    não usados no ajuste. A divisão deve ocorrer antes de decisões guiadas pelo
    resultado. Estratificar preserva aproximadamente a proporção da classe-alvo.

    ![Os documentos anotados são separados em treino, com 75%, e teste reservado, com 25%. A validação das escolhas usa apenas o treino.](imagens/02_treino_teste.svg)
    '''), code('''
    import pandas as pd
    from sklearn.model_selection import train_test_split
    from sklearn.dummy import DummyClassifier
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

    dados = pd.read_csv("dados/documentos_classificacao.csv")
    treino, teste = train_test_split(dados, test_size=.25, random_state=42, stratify=dados["classe_alvo"])
    print("Treino:", len(treino), "| Teste reservado:", len(teste))
    display(pd.crosstab(index=["treino"], columns=treino["classe_alvo"], normalize="index").round(3))
    display(pd.crosstab(index=["teste"], columns=teste["classe_alvo"], normalize="index").round(3))
    '''), md('''
    ## 2. Linha de base antes do modelo

    Uma linha de base responde: o método supera uma regra trivial? Usaremos a classe
    mais frequente. Como as classes são quase equilibradas, a acurácia da maioria deve
    ficar perto de 50%. Com **desbalanceamento**, ela pode parecer alta e ainda ignorar
    inteiramente a classe de interesse.
    '''), code('''
    linha_base = DummyClassifier(strategy="most_frequent")
    linha_base.fit([[0]] * len(treino), treino["classe_alvo"])
    previsto_base = linha_base.predict([[0]] * len(teste))

    def metricas(y, previsto):
        return pd.Series({
            "acurácia": accuracy_score(y, previsto),
            "precisão": precision_score(y, previsto, pos_label="relevante", zero_division=0),
            "revocação": recall_score(y, previsto, pos_label="relevante", zero_division=0),
            "F1": f1_score(y, previsto, pos_label="relevante", zero_division=0),
        })

    metricas_base = metricas(teste["classe_alvo"], previsto_base)
    display(metricas_base.to_frame("linha de base").T.round(3))
    '''), md('''
    ### U08-A03 — Atividade — proteger o teste

    Explique por que não devemos escolher palavras, parâmetros ou regras após olhar os
    erros do teste repetidamente. Compare uma divisão estratificada e outra sem
    estratificação; registre proporções, semente e qual versão será preservada.

    **Dinâmica (25 minutos):** individual na execução; dupla na justificativa. Não
    escolha a divisão que produz a maior métrica.

    **Resposta:** escreva aqui.

    ## Passagem

    Fixados teste e linha de base, podemos comparar modelos. A avaliação seguinte não
    se limita a um número: separa tipos de erro e grupos afetados.
    ''')]


def modelos_erros() -> list[dict]:
    return [md('''
    # Modelos, métricas e análise de erros

    Regressão logística e árvore podem classificar, mas aprendem regras distintas. A
    primeira combina evidências numa fronteira linear; a segunda cria decisões
    sucessivas. Aqui usamos apenas metadados para tornar essas escolhas visíveis.

    ![Os rótulos observados e previstos são cruzados. A matriz separa verdadeiros e falsos positivos e negativos, que podem ter custos diferentes.](imagens/03_matriz_confusao.svg)
    '''), code('''
    import pandas as pd
    import matplotlib.pyplot as plt
    from sklearn.compose import ColumnTransformer
    from sklearn.preprocessing import OneHotEncoder
    from sklearn.pipeline import Pipeline
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression
    from sklearn.tree import DecisionTreeClassifier, plot_tree
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, ConfusionMatrixDisplay

    dados = pd.read_csv("dados/documentos_classificacao.csv")
    treino, teste = train_test_split(dados, test_size=.25, random_state=42, stratify=dados["classe_alvo"])
    colunas = ["periodo", "origem"]
    preparo = ColumnTransformer([("categorias", OneHotEncoder(handle_unknown="ignore"), colunas)])
    modelos = {
        "logística": Pipeline([("preparo", preparo), ("modelo", LogisticRegression(max_iter=1000, random_state=42))]),
        "árvore": Pipeline([("preparo", preparo), ("modelo", DecisionTreeClassifier(max_depth=3, min_samples_leaf=8, random_state=42))]),
    }

    def medir(y, previsto):
        return {"acurácia": accuracy_score(y, previsto), "precisão": precision_score(y, previsto, pos_label="relevante", zero_division=0), "revocação": recall_score(y, previsto, pos_label="relevante", zero_division=0), "F1": f1_score(y, previsto, pos_label="relevante", zero_division=0)}

    modelo_auditado = "árvore"  # fixado antes de consultar o teste
    previsoes = {}; resultados = []
    for nome, modelo in modelos.items():
        modelo.fit(treino[colunas], treino["classe_alvo"])
        previsoes[nome] = modelo.predict(teste[colunas])
        resultados.append({"modelo": nome, **medir(teste["classe_alvo"], previsoes[nome])})
    tabela_metricas = pd.DataFrame(resultados).set_index("modelo")
    display(tabela_metricas.round(3))
    '''), md('''
    ## 2. Métricas respondem a perguntas diferentes

    - **Acurácia:** parcela total correta.
    - **Precisão:** entre os previstos como relevantes, quantos eram relevantes?
    - **Revocação:** entre os relevantes, quantos foram encontrados?
    - **F1:** média harmônica de precisão e revocação.

    Escolher uma métrica é decidir qual erro importa. Em triagem documental, falso
    negativo pode ocultar uma fonte; em publicação automática, falso positivo pode ser
    mais danoso. A matriz de confusão conserva os quatro tipos de resultado. Fixamos
    a árvore para ilustrar a auditoria antes de ver o F1 do teste. Uma decisão de
    modelo baseada nesses números é exploratória e precisa de avaliação posterior
    em casos que ficaram fora da seleção.
    '''), code('''
    previsto_auditado = previsoes[modelo_auditado]
    ConfusionMatrixDisplay.from_predictions(teste["classe_alvo"], previsto_auditado, labels=["não relevante", "relevante"], cmap="Blues")
    plt.title(f"Matriz de confusão — {modelo_auditado} — teste reservado")
    plt.tight_layout(); plt.show()
    erros = teste.assign(previsto=previsto_auditado)
    erros = erros[erros["classe_alvo"] != erros["previsto"]]
    display(erros[["id_documento", "periodo", "origem", "texto", "classe_alvo", "previsto"]].head(10))
    '''), md('''
    ## 3. Desempenho entre grupos

    Uma média pode ocultar dano concentrado. Calculamos métricas por período no mesmo
    teste. Grupos pequenos produzem estimativas instáveis; o resultado é uma auditoria
    descritiva, não certificado de equidade.
    '''), code('''
    auditoria = []
    avaliacao = teste.assign(previsto=previsto_auditado)
    for periodo, grupo in avaliacao.groupby("periodo"):
        auditoria.append({"periodo": periodo, "n": len(grupo), **medir(grupo["classe_alvo"], grupo["previsto"])})
    metricas_grupo = pd.DataFrame(auditoria).set_index("periodo")
    display(metricas_grupo.round(3))
    '''), md('''
    ### U08-A04 — Atividade integrada — escolher pelo custo do erro

    Escolha logística ou árvore após comparar linha de base, quatro métricas, matriz,
    cinco erros e grupos. Declare qual erro é mais custoso para uma pergunta de
    Humanidades e se a diferença entre grupos muda sua decisão. Trate a escolha como
    provisória e descreva em que novos documentos faria a avaliação final.

    **Dinâmica (35 minutos):** grupos de três assumem papéis de pesquisador, responsável
    pelo acervo e pessoa afetada pela decisão. Produzam uma escolha e uma objeção.

    **Resposta:** escreva aqui.

    ## Passagem

    Metadados sozinhos não leem o documento. O próximo notebook representa palavras
    por TF-IDF, compara com a linha de base e preserva o retorno aos textos errados.
    ''')]


def textos() -> list[dict]:
    return [md('''
    # Classificação de textos: TF-IDF e embeddings

    TF-IDF representa documentos por palavras ou sequências curtas, ponderadas pela
    frequência no documento e raridade na coleção. Embeddings representam proximidades
    aprendidas em espaços densos. Ambos são representações parciais, não o texto em si.

    ![Do mesmo texto partem dois caminhos de representação, TF-IDF e embeddings. A comparação de classificadores usa as mesmas partições.](imagens/04_representacoes.svg)
    '''), md('''
    ## 1. Um modelo textual reproduzível e offline

    Ajustamos o vocabulário somente no treino por meio de um `Pipeline`; assim o teste
    não informa quais termos devem existir. Usamos regressão logística por oferecer
    coeficientes inspecionáveis. O objetivo não é decorar parâmetros, mas acompanhar a
    cadeia texto → vetor → modelo → erro.
    '''), code('''
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import Pipeline
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, ConfusionMatrixDisplay

    dados = pd.read_csv("dados/documentos_classificacao.csv")
    treino, teste = train_test_split(dados, test_size=.25, random_state=42, stratify=dados["classe_alvo"])
    classificador_textual = Pipeline([
        ("tfidf", TfidfVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)),
        ("modelo", LogisticRegression(max_iter=1000, random_state=42)),
    ])
    classificador_textual.fit(treino["texto"], treino["classe_alvo"])
    previsto_texto = classificador_textual.predict(teste["texto"])
    metricas_texto = pd.Series({
        "acurácia": accuracy_score(teste["classe_alvo"], previsto_texto),
        "precisão": precision_score(teste["classe_alvo"], previsto_texto, pos_label="relevante"),
        "revocação": recall_score(teste["classe_alvo"], previsto_texto, pos_label="relevante"),
        "F1": f1_score(teste["classe_alvo"], previsto_texto, pos_label="relevante"),
    })
    display(metricas_texto.to_frame("TF-IDF + logística").T.round(3))
    '''), md('''
    ## 2. O que o modelo textual utilizou?

    Coeficientes positivos aproximam termos associados a “relevante” no treino;
    negativos, a “não relevante”. Eles não medem importância histórica nem significado
    intrínseco. Termos de período podem denunciar atalho: desempenho alto apoiado em
    marcas contextuais que talvez mudem fora desta coleção.
    '''), code('''
    termos = classificador_textual.named_steps["tfidf"].get_feature_names_out()
    coef = classificador_textual.named_steps["modelo"].coef_[0]
    extremos = pd.DataFrame({"termo": termos, "coeficiente": coef})
    display(pd.concat([extremos.nsmallest(8, "coeficiente"), extremos.nlargest(8, "coeficiente")]).sort_values("coeficiente"))

    avaliacao_texto = teste.assign(previsto=previsto_texto)
    erros_texto = avaliacao_texto[avaliacao_texto["classe_alvo"] != avaliacao_texto["previsto"]]
    display(erros_texto[["id_documento", "texto", "classe_alvo", "previsto"]].head(10))
    '''), md('''
    ## O que o teste aleatório representa?

    Os excertos simulados repetem moldes de frase com números diferentes. Se as cópias ficam em treino e teste, uma métrica alta pode refletir o reconhecimento desses moldes. A célula remove o sufixo numérico somente para identificar o grupo de origem, conta a sobreposição e aplica duas divisões alternativas ao mesmo procedimento fixado. A divisão por molde preserva versões juntas. A temporal ajusta em 1890–1899 e avalia em 1900–1909.
    '''), code(r'''
    from sklearn.base import clone
    from sklearn.model_selection import GroupShuffleSplit

    molde = dados["texto"].str.replace(r" registro [0-9]+$", "", regex=True)
    compartilhados = set(molde[treino.index]) & set(molde[teste.index])
    print("Moldes compartilhados na divisão aleatória:", len(compartilhados))

    i_treino, i_teste = next(GroupShuffleSplit(n_splits=1, test_size=.25, random_state=42).split(dados, groups=molde))
    anterior = dados["periodo"].eq("1890–1899")

    def comparar_particao(treino_alternativo, teste_alternativo):
        procedimento = clone(classificador_textual)
        procedimento.fit(treino_alternativo["texto"], treino_alternativo["classe_alvo"])
        real = teste_alternativo["classe_alvo"]
        previsto = procedimento.predict(teste_alternativo["texto"])
        return {
            "n_teste": len(real),
            "relevantes": int(real.eq("relevante").sum()),
            "acurácia": accuracy_score(real, previsto),
            "revocação": recall_score(real, previsto, pos_label="relevante", zero_division=0),
        }

    assert not (set(molde.iloc[i_treino]) & set(molde.iloc[i_teste]))
    comparacao_particoes = pd.DataFrame({
        "grupo de moldes": comparar_particao(dados.iloc[i_treino], dados.iloc[i_teste]),
        "período posterior": comparar_particao(dados.loc[anterior], dados.loc[~anterior]),
    }).T
    display(comparacao_particoes.round(3))
    '''), md('''
    A divisão aleatória compartilha 16 moldes. Ao reservar moldes inteiros, o teste contém 35 excertos e a acurácia é 65,7%. No teste temporal, com 80 excertos, a acurácia é 95%. O resultado temporal pode se apoiar em moldes parecidos nos dois períodos. As partições mudam também a composição e o tamanho do teste, então a diferença serve para investigar transferência, não para atribuir toda a queda a um único fator. Escolha a partição com base no uso e reserve uma nova avaliação se esta auditoria orientar alterações no modelo.

    ## 3. Onde entram embeddings?

    Um embedding troca milhares de contagens esparsas por vetores densos aprendidos em
    grandes coleções. Pode aproximar paráfrases sem palavras idênticas, mas carrega
    vieses, domínio, versão e custo do modelo de origem. Nesta unidade ele é introduzido
    conceitualmente; executar um modelo remoto tornaria a aula dependente de rede e
    enviaria textos a terceiros. Uma comparação controlada pertence à Unidade 12.

    ### U08-A05 — Atividade — termos, atalhos e erros

    Inspecione os termos extremos e todos os erros textuais. Identifique um termo
    substantivo, um possível atalho e um caso ambíguo. Proponha uma nova rodada de
    anotação ou teste temporal capaz de desafiar o resultado.

    **Dinâmica (30 minutos):** duplas; uma pessoa lê a tabela e outra retorna ao texto.
    Troquem papéis antes de formular a proposta.

    **Resposta:** escreva aqui.

    ## Passagem

    A oficina reúne definição, avaliação e leitura dos erros. Classificar só entra no
    projeto quando a categoria e o custo de seus erros forem defensáveis.
    ''')]


def oficina() -> list[dict]:
    return [md('''
    # Oficina — protótipo e análise dos erros

    **Produto.** Uma nova seção no mesmo relatório-notebook cumulativo, a partir da ficha da Unidade 7. Escolha regressão para uma resposta numérica ou classificação para uma resposta categórica. Se a base ainda for insuficiente, registre a não adoção e diga qual evidência ajudaria a retomar a tarefa.

    ![A linha de base e o modelo candidato são preparados antes da comparação no mesmo conjunto de teste. A inspeção de erros informa a decisão de uso.](imagens/05_cadeia_entrega.svg)
    '''), md('''
    ## Roteiro de 75 minutos

    | Tempo | Ação | Evidência no notebook |
    |---:|---|---|
    | 0–12 | definir uso e custo dos erros | pergunta decisória |
    | 12–25 | conferir medida ou guia de anotação | unidade, regra e caso limítrofe |
    | 25–38 | reservar teste e criar base | divisão documentada |
    | 38–55 | comparar ao menos um modelo à linha de base | métricas e casos de erro |
    | 55–65 | ler erros e grupos | tabela comentada |
    | 65–75 | revisar decisão | limite e próximo teste |

    ### U08-A06 — Oficina — incremento do relatório-notebook

    **Dinâmica.** Trabalhe no próprio projeto. Mostre a definição da resposta, as partições, a linha de base, o modelo, a interpretação de casos e o alcance do teste. Em regressão, informe MAE e RMSE na unidade da resposta e mostre uma subestimação e uma superestimação. Em classificação, mostre a matriz de confusão, explique o custo dos erros e justifique o limiar. Nos dois percursos, retome um caso para dizer como o modelo chegou à estimativa e examine o que acontece por grupo quando houver casos suficientes.

    **Resposta:** inclua no mesmo relatório-notebook.

    ### U08-A07 — Revisão por pares — reconstruir a decisão

    **Dinâmica (20 minutos):** sem explicação oral, o colega tenta localizar finalidade,
    regra, teste reservado, base, custo do erro, três casos e limite de generalização.
    Registra um ponto claro, uma dúvida e uma mudança prioritária. O autor implementa a
    mudança ou justifica a não implementação.

    **Resposta:** anexe parecer e decisão ao final da seção.

    ## Critérios de avaliação

    Coerência da resposta; prevenção de vazamento; comparação à linha de base; escolha
    justificada de métricas; inspeção qualitativa; auditoria entre grupos; integração ao
    problema humanístico; reprodutibilidade e prudência na generalização.

    ## Fechamento

    Classificação não descobre automaticamente essências: operacionaliza uma decisão.
    A Unidade 9 inverterá o ponto de partida e perguntará o que ocorre quando não há
    categorias prévias — sem transformar agrupamentos em grupos naturais.
    ''')]


def materiais() -> None:
    notebooks = (
        ("Guia", "00_guia_da_unidade.ipynb"),
        ("Regressão linear e diagnóstico", "01_regressao_linear_e_diagnostico.ipynb"),
        ("Teste municipal de regressão e classificação", "02_avaliacao_municipal.ipynb"),
        ("Categorias, anotação e concordância", "01_categorias_anotacao_e_concordancia.ipynb"),
        ("Partição e linha de base para textos", "02_treinamento_teste_e_linha_de_base.ipynb"),
        ("Modelos e erros de classificação", "03_modelos_metricas_e_erros.ipynb"),
        ("Classificação textual", "04_classificacao_textual_tfidf_e_embeddings.ipynb"),
        ("Oficina de modelagem e avaliação", "05_oficina_classificacao.ipynb"),
    )
    (UNIDADE / "README.md").write_text(f'''# Unidade 8 — Regressão, classificação e análise dos erros

## Ordem de estudo

Siga a ordem da tabela. Comece com a regressão linear e depois compare os dois
tipos de modelo nos mesmos municípios reservados. A trilha textual retoma o
protocolo e introduz anotação, representação e auditoria. Na oficina, escolha a
resposta que corresponde à ficha do seu projeto.

## Abrir no Google Colab

{tabela_links_colab("unidade_08", notebooks)}

No Colab, execute **Preparação do ambiente** nos notebooks com código. A oficina é
discursiva e atualiza o mesmo projeto cumulativo.

## Materiais

- [Base municipal](../unidade_07/dados/municipios_culturais.csv): 150 municípios simulados da Unidade 7.
- [Dados textuais](dados/): documentos sintéticos, amostra anotada, dicionário e proveniência.
- `exercicios_unidade_08_texto.md`: vinte questões;
- `gabaritos/`: exemplos completos de resolução;
- `referencias.md`, `imagens/` e `revisores/`: sustentação acadêmica e editorial.

Os dados são inteiramente fictícios e não sustentam afirmações históricas reais.
''', encoding="utf-8")
    (UNIDADE / "referencias.md").write_text('''# Referências da Unidade 8

- ARTSTEIN, Ron; POESIO, Massimo. Inter-coder agreement for computational linguistics.
  *Computational Linguistics*, v. 34, n. 4, 2008. DOI: 10.1162/coli.07-034-R2.
- JURAFSKY, Daniel; MARTIN, James H. *Speech and Language Processing*. 3. ed., rascunho.
  Capítulos sobre classificação textual, regressão logística e avaliação.
- PEDREGOSA, Fabian et al. Scikit-learn: Machine Learning in Python. *JMLR*, v. 12,
  2011. Biblioteca usada nos experimentos reproduzíveis.
- SALTON, Gerard; BUCKLEY, Christopher. Term-weighting approaches in automatic text
  retrieval. *Information Processing & Management*, v. 24, n. 5, 1988.
- BENDER, Emily M. et al. On the dangers of stochastic parrots. In: *FAccT*, 2021.
  DOI: 10.1145/3442188.3445922. Apoia a crítica de escala, documentação e vieses.
- SCULLEY, D. et al. Hidden technical debt in machine learning systems. In: *NeurIPS*,
  2015. Apoia a atenção a vazamento, dependências e mudança de distribuição.

Documentação técnica consultada: guias oficiais do scikit-learn sobre divisão de
dados, métricas, `DummyClassifier`, TF-IDF, regressão logística e árvores.
''', encoding="utf-8")
    questoes = [
        ("Uma categoria-alvo deve ser:", ["tratada como natural", "operacionalizada por regra e exemplos", "definida pelo algoritmo", "mantida sem casos limítrofes"]),
        ("Concordância alta entre anotadores:", ["prova causalidade", "elimina adjudicação", "não prova validade do construto", "dispensa o guia"]),
        ("Adjudicação serve para:", ["resolver e documentar desacordos", "apagar rótulos originais", "treinar no teste", "maximizar acurácia"]),
        ("O conjunto de teste deve ser usado para:", ["criar o vocabulário", "escolher a categoria", "corrigir cada regra", "avaliar casos não usados no ajuste"]),
        ("A estratificação procura:", ["ordenar documentos", "preservar aproximadamente as proporções das classes", "aumentar a amostra", "remover casos ambíguos"]),
        ("Uma linha de base permite:", ["comparar o modelo a uma regra trivial", "provar validade", "substituir o teste", "eliminar desbalanceamento"]),
        ("Há vazamento quando:", ["o treino tem rótulos", "há erros", "informação do teste orienta o treinamento", "o modelo usa palavras"]),
        ("Acurácia é:", ["a proporção de positivos", "a parcela total de previsões corretas", "a média dos coeficientes", "a concordância entre anotadores"]),
        ("Precisão da classe positiva pergunta:", ["quantos casos existem", "quantos negativos foram encontrados", "quantos erros há no treino", "quantos positivos previstos eram positivos"]),
        ("Revocação da classe positiva pergunta:", ["quantos positivos existentes foram encontrados", "quantas previsões totais estavam corretas", "quantos termos existem", "qual é a classe majoritária"]),
        ("F1 combina:", ["acurácia e tamanho", "treino e teste", "precisão e revocação", "kappa e baseline"]),
        ("A matriz de confusão mostra:", ["somente acertos", "combinações entre observado e previsto", "coeficientes TF-IDF", "apenas falsos negativos"]),
        ("O desbalanceamento pode:", ["garantir F1 alto", "eliminar falsos positivos", "tornar o teste desnecessário", "tornar a acurácia isolada enganosa"]),
        ("Uma árvore excessivamente profunda tende a:", ["capturar regras específicas do treino", "ser sempre causal", "dispensar categorias", "impedir qualquer erro"]),
        ("TF-IDF representa documentos por:", ["coordenadas geográficas", "classes adjudicadas", "termos ponderados por frequência e raridade", "relações causais"]),
        ("O vocabulário TF-IDF deve ser ajustado:", ["no conjunto completo", "somente no treino", "somente nos erros", "depois de ler o teste"]),
        ("Um coeficiente de termo mede:", ["importância histórica intrínseca", "causalidade lexical", "qualidade da fonte", "associação daquele termo no modelo"]),
        ("Embeddings são:", ["representações densas aprendidas", "rótulos humanos", "matrizes de confusão", "guias de anotação"]),
        ("Métricas por grupo ajudam a:", ["provar equidade", "substituir leitura", "detectar desempenho desigual", "aumentar automaticamente a amostra"]),
        ("Sem categoria defensável, a entrega deve:", ["fabricar rótulos", "justificar a não adoção", "usar o teste como treino", "omitir a decisão"]),
    ]
    linhas = ["# U08-A08 — Exercícios de múltipla escolha", ""]
    for i, (enunciado, opcoes) in enumerate(questoes, 1):
        linhas += [f"## Questão {i}", enunciado + "  ", "  ".join(f"{letra}) {opcao}." for letra, opcao in zip("ABCD", opcoes)), ""]
    (UNIDADE / "exercicios_unidade_08_texto.md").write_text("\n".join(linhas), encoding="utf-8")


def gabaritos() -> None:
    p = UNIDADE / "gabaritos"; p.mkdir(parents=True, exist_ok=True)
    (p / "README.md").write_text('''# Gabaritos da Unidade 8

| Atividade | Notebook e título | Arquivo |
|---|---|---|
| U08-A01 | 00 — categoria ou descoberta? | `gabarito_00_guia.md` |
| U08-A02 | 01 — revisar o guia | `gabarito_01_anotacao.md` |
| U08-A03 | 02 — proteger o teste | `gabarito_02_treino_teste.md` |
| U08-A04 | 03 — custo do erro | `gabarito_03_modelos_erros.md` |
| U08-A05 | 04 — termos, atalhos e erros | `gabarito_04_textos.md` |
| U08-A06 | 05 — oficina | `gabarito_05_oficina.md` |
| U08-A07 | 05 — revisão por pares | `gabarito_05_oficina.md` |
| U08-A08 | exercícios | `gabarito_exercicios_multipla_escolha.md` |
| U08-A09 | regressão e diagnóstico | [Gabarito](gabarito_avaliacao_municipal.md#regressão-e-diagnóstico) |
| U08-A10 | teste e decisão | [Gabarito](gabarito_avaliacao_municipal.md#teste-e-decisão) |
''', encoding="utf-8")
    respostas = {
        "gabarito_avaliacao_municipal.md": """# Gabarito — modelos municipais

## Regressão e diagnóstico

**Atividade associada:** U08-A09.

Na reta simples, a associação com renda reúne diferenças que também podem acompanhar
urbanização, escolaridade, distância e região. Ao incluir esses termos, muda a
comparação. A sensibilidade a M150 deve comparar os dois ajustes nos mesmos 149
municípios, com RMSE de 0,5487 e 0,5475. Um efeito de política cultural exigiria definir
a intervenção, o momento em que ocorre e como obter casos ou períodos comparáveis.

## Teste e decisão

**Atividade associada:** U08-A10.

A regressão reduziu o MAE de 0,599 para 0,382 no teste. Na classificação, as duas
regras acertaram 20 dos 30 municípios. Com os custos escolhidos, a logística custou
11 e a regra da maioria, 10. O limiar deve ser escolhido pela validação. Se a mudança
de custo surgir da inspeção do teste, prepare outro conjunto independente para
estimar o desempenho da nova decisão. M093 foi classificado como não e está
registrado como sim. Confira a definição de presença e a proveniência do campo.
""",
        "gabarito_00_guia.md": '''# Gabarito — contrato classificatório

**Atividade associada:** U08-A01 — Discussão em duplas — categoria ou descoberta?

“Contém hospital” é regra lexical verificável, mas inclui anúncio lateral. “Relevante
para saúde pública” exige interpretar assunto e contexto. Unidade: excerto. Um teatro
beneficente para hospital é limítrofe. Falso negativo oculta fonte potencial; falso
positivo aumenta leitura manual. **Resposta-modelo:** usar relevância quando a pesquisa
requer pertinência temática, com guia, dupla anotação e busca lexical como baseline.
''',
        "gabarito_01_anotacao.md": '''# Gabarito — anotação

**Atividade associada:** U08-A02 — Atividade integrada — revisar o guia pelos desacordos

O resultado executado é acordo bruto de 84,4% e kappa próximo de 0,690. D004 menciona
programação e saúde; as justificativas divergem sobre centralidade. Regra revisada:
“classifique como relevante somente se saúde motivar a ação principal; benefício
financeiro sem discussão sanitária não basta”. Novo teste: notícia de concerto cuja
renda compra medicamentos. A adjudicação é registrada, sem apagar A e B.
''',
        "gabarito_02_treino_teste.md": '''# Gabarito — treino e teste

**Atividade associada:** U08-A03 — Atividade — proteger o teste

A divisão estratificada com semente 42 produz 120 casos de treino e 40 de teste, com
20 casos por classe no teste. O baseline escolhe “não relevante” no empate: tem
acurácia 0,50, mas precisão, revocação e F1 iguais a zero para “relevante”. Isso mostra
por que acurácia isolada pode ocultar a falha completa na classe de interesse.
Escolher outra semente por melhorar o resultado vazaria informação da
avaliação para a decisão; preservo a divisão pré-registrada.
''',
        "gabarito_03_modelos_erros.md": '''# Gabarito — modelos e erros

**Atividade associada:** U08-A04 — Atividade integrada — escolher pelo custo do erro

Com apenas período e origem, os modelos não leem conteúdo e tendem a ficar próximos da
linha de base. Para triagem inclusiva, priorizo revocação, mas rejeito um modelo que
marca tudo como relevante: a precisão e a carga de leitura importam. A matriz e os
excertos mostram que o erro não é mero número. Relato métricas por período com `n` e
não afirmo equidade, pois há só 20 casos de teste por classe e dados sintéticos. Se os números
orientarem uma escolha para adoção, ela é provisória. Eu reservaria um conjunto de
outros documentos para avaliar o modelo depois dessa decisão.
''',
        "gabarito_04_textos.md": '''# Gabarito — classificação textual

**Atividade associada:** U08-A05 — Atividade — termos, atalhos e erros

“vacinação” é termo substantivamente coerente; “salubridade pública” e “serviço
sanitário” podem funcionar como atalhos temporais. Um anúncio de remédio junto da
programação é ambíguo: palavra temática não garante centralidade. Proponho reservar o
período 1900–1909 inteiro como teste temporal e anotar novamente todos os textos
mistos, ocultando o rótulo anterior. Queda de desempenho indicaria dependência do
vocabulário do período, não simples falha técnica.
''',
        "gabarito_05_oficina.md": '''# Gabarito — oficina

**Atividades associadas:**

- U08-A06 — Oficina — incremento do relatório-notebook
- U08-A07 — Revisão por pares — reconstruir a decisão

## Exemplo de classificação

Pergunta: quais cartas devem ser priorizadas para leitura sobre migração? Categoria:
relevante quando deslocamento territorial é assunto, não simples topônimo. O notebook
preserva 25% para teste, compara maioria e TF-IDF, justifica revocação, apresenta matriz
e lê cinco falsos negativos. A métrica por década mostra onde falta anotação.

## Exemplo de regressão

Pergunta: quantos minutos cada transcrição exigirá para revisão? As páginas do
mesmo jornal ficam juntas na partição. O teste reserva jornais que não participaram
do desenvolvimento. Compare a regressão com a média do treino em MAE e RMSE,
sempre em minutos. Abra uma subestimação grande e confira se as digitalizações
mais antigas ficaram desproporcionalmente mal descritas. Indique se a melhora
sustenta usar a estimativa para planejar revisões, registrando o alcance do teste.

## Exemplo de parecer

Ponto claro: teste reservado antes do vocabulário. Dúvida: “mudança” aparece como
atalho? Prioridade: testar outra década. Decisão: aceita; acrescentado teste temporal e
conclusão limitada à coleção.
''',
    }
    for nome, texto in respostas.items(): (p / nome).write_text(texto, encoding="utf-8")
    justificativas = ["regra operacional", "consistência não é validade", "documenta resolução", "casos não usados", "preserva proporções", "comparação trivial", "teste influencia treino", "proporção correta", "positivos previstos", "positivos encontrados", "média harmônica", "tipos de resultado", "acurácia pode enganar", "sobreajuste", "frequência e raridade", "evita vazamento", "associação no modelo", "vetores densos", "desigualdade entre grupos", "não adoção coerente"]
    letras = list("BCADBACBDACBDACBDACB")
    tabela = ["# Gabarito — múltipla escolha", "", "**Atividade associada:** U08-A08 — Exercícios de múltipla escolha", "", "| Questão | Resposta | Justificativa |", "|---:|:---:|---|"]
    for i, (letra, just) in enumerate(zip(letras, justificativas), 1): tabela.append(f"| {i} | {letra} | {just}. |")
    tabela += ["", "**Exemplo de raciocínio (Questão 10):** se existem 20 relevantes e o modelo encontra 12, a revocação é 12/20 = 0,60. Os falsos positivos não entram nesse denominador; eles afetam a precisão."]
    (p / "gabarito_exercicios_multipla_escolha.md").write_text("\n".join(tabela) + "\n", encoding="utf-8")


def revisores() -> None:
    p = UNIDADE / "revisores"; p.mkdir(parents=True, exist_ok=True)
    (p / "README.md").write_text("# Revisores da Unidade 8\n\nExecute os seis pareceres e consolide correções antes da publicação.\n", encoding="utf-8")
    itens = [("01_nivel_academico.md", "Nível acadêmico", "validade das categorias, avaliação fora da amostra e precisão conceitual"), ("02_didatica.md", "Didática", "encadeamento, explicação antes do código e carga para estudantes de Humanidades"), ("03_alinhamento.md", "Alinhamento", "ementa, transição da Unidade 7 e preparação da Unidade 9"), ("04_humanidades_digitais.md", "Humanidades digitais", "interpretação, retorno aos documentos e não reificação das classes"), ("05_referencias.md", "Referências", "bibliografia acadêmica e documentação técnica primária"), ("06_tecnico_acessibilidade.md", "Técnica e acessibilidade", "execução, vazamento, sementes, rótulos e SVGs acessíveis")]
    for arq, tit, foco in itens: (p/arq).write_text(f"# Revisor — {tit}\n\nAvalie {foco}. Para cada achado, indique local, evidência, gravidade e correção verificável. Conclua com aprovado, aprovado com ajustes ou requer revisão.\n", encoding="utf-8")
    (p/"matriz_de_avaliacao.md").write_text("# Matriz de avaliação\n\n| Critério | Insuficiente | Adequado | Excelente |\n|---|---|---|---|\n| Categoria | implícita | guia básico | casos limítrofes revisam o guia |\n| Avaliação | treino = teste | teste reservado | baseline, erros e grupos |\n| Interpretação | só métrica | lê casos | erros reorientam o argumento |\n| Entrega | arquivo isolado | integra projeto | adoção ou recusa justificada |\n", encoding="utf-8")
    (p/"modelo_de_parecer.md").write_text("# Parecer da Unidade 8\n\n**Revisor:**  \n**Data:**  \n**Decisão:**  \n\n## Evidências\n\n## Correções prioritárias\n\n## Verificação\n", encoding="utf-8")


def main() -> None:
    for pasta in [UNIDADE, DADOS, UNIDADE / "imagens"]: pasta.mkdir(parents=True, exist_ok=True)
    criar_dados()
    imagens = [
        ("00_percurso_classificacao.svg", "Classificar é uma cadeia de decisões", "Categoria, anotação, separação, modelo e auditoria.", ["Categoria", "Anotação", "Treino|e teste", "Auditoria"], "A qualidade começa antes do algoritmo e termina nos casos."),
        ("01_anotacao.svg", "Da definição à adjudicação", "Fluxo de anotação independente e revisão do guia.", ["Conceito|e guia", "Anotação|independente", "Desacordos", "Adjudicação"], "Discordâncias são evidência para revisar a regra."),
        ("02_treino_teste.svg", "O teste permanece reservado", "Dados anotados dividem-se entre treino e teste.", ["Dados|anotados", "Treino|ajusta", "Teste|avalia"], "Consultar repetidamente o teste contamina a avaliação."),
        ("03_matriz_confusao.svg", "Quatro resultados, custos diferentes", "Verdadeiros e falsos positivos e negativos.", ["Observado", "Previsto", "Matriz|de confusão", "Custo|do erro"], "Uma métrica única não preserva todos os tipos de erro."),
        ("04_representacoes.svg", "Representar não é reproduzir", "Comparação conceitual entre TF-IDF e embeddings.", ["Texto", "TF-IDF|termos", "Embeddings|vetores", "Modelo"], "Toda representação seleciona sinais e perde contexto."),
        ("05_cadeia_entrega.svg", "Da regra à decisão responsável", "Entrega liga guia, avaliação, casos e limites.", ["Guia", "Baseline", "Erros", "Decisão"], "O mesmo relatório registra adoção ou não adoção."),
    ]
    for item in imagens: svg(*item)
    salvar("00_guia_da_unidade.ipynb", guia())
    salvar("01_regressao_linear_e_diagnostico.ipynb", regressao_diagnostico())
    salvar("02_avaliacao_municipal.ipynb", avaliacao_municipal())
    salvar("01_categorias_anotacao_e_concordancia.ipynb", anotacao())
    salvar("02_treinamento_teste_e_linha_de_base.ipynb", treino_teste())
    salvar("03_modelos_metricas_e_erros.ipynb", modelos_erros())
    salvar("04_classificacao_textual_tfidf_e_embeddings.ipynb", textos())
    salvar("05_oficina_classificacao.ipynb", oficina(), dados=False)
    materiais(); gabaritos(); revisores()
    (UNIDADE/"imagens"/"README.md").write_text("# Ilustrações da Unidade 8\n\nSVGs autorais, locais, acessíveis e licenciados com o restante do repositório.\n", encoding="utf-8")
    (RAIZ/"notes"/"plano_unidade_08.md").write_text('''# Plano de execução — Unidade 8

1. Recuperar a ficha da Unidade 7 e ajustar regressão linear simples, múltipla e com interação.
2. Separar treino, validação e teste. Comparar regressão e classificação nos mesmos municípios reservados.
3. Definir e anotar categorias em documentos. Comparar linhas de base, logística, árvore e TF-IDF.
4. Auditar casos, grupos, partição e pistas do modelo. Documentar a decisão de uso ou revisão.
5. Incorporar ao relatório-notebook um protótipo de regressão ou classificação, ou justificar o adiamento.

A prova de execução inclui os sete notebooks com código, a oficina discursiva,
os arquivos de dados, as atividades e os links para o Colab.
''', encoding="utf-8")


if __name__ == "__main__": main()
