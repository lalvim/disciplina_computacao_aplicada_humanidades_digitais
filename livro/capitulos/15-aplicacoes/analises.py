"""Reexecuta as análises do Capítulo 15 com os dados fictícios distribuídos."""

import csv
import re
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path
from statistics import mean

PASTA = Path(__file__).resolve().parent
DADOS = PASTA / "dados"
IMAGENS = PASTA / "imagens"


def ler_csv(nome):
    with (DADOS / f"{nome}.csv").open(encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def palavras(texto):
    return re.findall(r"[^\W\d_]+", texto.casefold())


def variantes(versos, preservar_pontuacao=True):
    """Compara os versos já alinhados pelo número no corpus didático."""
    padrao = r"\w+|[^\w\s]" if preservar_pontuacao else r"\w+"
    saida = []
    for verso in versos:
        original = re.findall(padrao, verso["E1"])
        revisado = re.findall(padrao, verso["E2"])
        comparador = SequenceMatcher(None, original, revisado, autojunk=False)
        alteracoes = [
            (" ".join(original[inicio:fim]), " ".join(revisado[novo_inicio:novo_fim]))
            for tipo, inicio, fim, novo_inicio, novo_fim in comparador.get_opcodes()
            if tipo != "equal"
        ]
        if alteracoes:
            saida.append((int(verso["verso"]), alteracoes))
    return saida


def alinhar_versos(original, revisao):
    """Alinha em ordem pelo menor custo de troca, inserção ou omissão."""
    lacuna = 0.45
    tokens_originais = [palavras(verso) for verso in original]
    tokens_revisados = [palavras(verso) for verso in revisao]
    custos = {(0, 0): 0.0}
    anterior = {}
    for i in range(1, len(original) + 1):
        custos[i, 0], anterior[i, 0] = i * lacuna, (i - 1, 0)
    for j in range(1, len(revisao) + 1):
        custos[0, j], anterior[0, j] = j * lacuna, (0, j - 1)
    for i, primeira in enumerate(tokens_originais, 1):
        for j, segunda in enumerate(tokens_revisados, 1):
            similaridade = SequenceMatcher(None, primeira, segunda, autojunk=False).ratio()
            opcoes = [
                (custos[i - 1, j - 1] + 1 - similaridade, (i - 1, j - 1)),
                (custos[i - 1, j] + lacuna, (i - 1, j)),
                (custos[i, j - 1] + lacuna, (i, j - 1)),
            ]
            custos[i, j], anterior[i, j] = min(opcoes, key=lambda opcao: opcao[0])

    i, j = len(original), len(revisao)
    alinhamento = []
    while i or j:
        previo_i, previo_j = anterior[i, j]
        alinhamento.append((i if i != previo_i else None, j if j != previo_j else None))
        i, j = previo_i, previo_j
    return alinhamento[::-1]


def proporcoes_votos(municipios, unidade):
    """Soma numerador e denominador antes de calcular a proporção."""
    grupos = defaultdict(list)
    for registro in municipios:
        grupos[registro[unidade]].append(registro)
    saida = {}
    for grupo, linhas in grupos.items():
        votos = sum(int(linha["votos_candidatura"]) for linha in linhas)
        validos = sum(int(linha["votos_validos"]) for linha in linhas)
        saida[grupo] = (votos, validos, votos / validos)
    return saida


def mostrar_votos(resultados):
    for unidade, (votos, validos, proporcao) in resultados.items():
        print(f"{unidade}: {votos}/{validos} = {proporcao:.2%}")


def mapa_eleitoral(municipios, destino=None):
    """Plota as três divisões da mesma malha com uma escala de cores comum."""
    import matplotlib.pyplot as plt
    from matplotlib import colormaps
    from matplotlib.cm import ScalarMappable
    from matplotlib.colors import Normalize
    from matplotlib.patches import Rectangle
    from matplotlib.ticker import PercentFormatter

    figura, paineis = plt.subplots(1, 3, figsize=(10.5, 3.1), layout="constrained")
    cores = colormaps["Blues"]
    escala = Normalize(0, 1)
    por_celula = {(int(m["coluna"]), int(m["linha"])): m for m in municipios}
    for eixo, unidade, titulo in zip(
        paineis, ("municipio", "regiao", "faixa"),
        ("Municípios", "Oeste e Leste", "Norte e Sul"),
    ):
        taxas = proporcoes_votos(municipios, unidade)
        posicoes = defaultdict(list)
        for (x, y), municipio in por_celula.items():
            grupo = municipio[unidade]
            taxa = taxas[grupo][2]
            eixo.add_patch(Rectangle((x, y), 1, 1, color=cores(escala(taxa)), linewidth=0))
            posicoes[grupo].append((x, y))
            for dx, dy, inicio, fim in (
                (-1, 0, (x, y), (x, y + 1)),
                (1, 0, (x + 1, y), (x + 1, y + 1)),
                (0, -1, (x, y), (x + 1, y)),
                (0, 1, (x, y + 1), (x + 1, y + 1)),
            ):
                vizinho = por_celula.get((x + dx, y + dy))
                if vizinho is None or vizinho[unidade] != grupo:
                    eixo.plot((inicio[0], fim[0]), (inicio[1], fim[1]), color="#263944", linewidth=1.2)
        for grupo, celulas in posicoes.items():
            x = mean(celula[0] for celula in celulas) + 0.5
            y = mean(celula[1] for celula in celulas) + 0.5
            taxa = taxas[grupo][2]
            percentual = f"{taxa:.0%}" if unidade == "municipio" else f"{taxa:.2%}"
            rotulo = f"{grupo}\n{percentual}".replace(".", ",")
            eixo.text(x, y, rotulo, ha="center", va="center", color="#101820",
                      bbox={"facecolor": "white", "edgecolor": "none", "pad": 2})
        eixo.set(xlim=(-0.03, 3.03), ylim=(-0.03, 2.03), aspect="equal", title=titulo)
        eixo.axis("off")
    legenda = figura.colorbar(ScalarMappable(norm=escala, cmap=cores), ax=paineis, shrink=0.77)
    legenda.ax.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
    legenda.set_label("Votos válidos da candidatura")
    if destino is not None:
        figura.savefig(destino, dpi=180)
    return figura


def recuperar(documentos, perguntas, vocabulario):
    """Compara recuperação por palavras e por equivalências explícitas."""
    expressoes = defaultdict(list)
    for entrada in vocabulario:
        expressoes[entrada["conceito"]].append(entrada["expressao"].casefold())

    def conceitos_documento(texto):
        texto = texto.casefold()
        return {
            conceito for conceito, frases in expressoes.items()
            if any(frase in texto for frase in frases)
        }

    saida = []
    for pergunta in perguntas:
        termos = set(pergunta["termos"].split("|"))
        conceitos = set(pergunta["conceitos"].split("|"))
        pontuacoes = []
        for documento in sorted(documentos, key=lambda linha: linha["id"]):
            texto = documento["trecho"]
            pontuacoes.append((
                documento["id"],
                len(termos & set(palavras(texto))),
                len(conceitos & conceitos_documento(texto)),
            ))
        por_palavras = max(pontuacoes, key=lambda item: item[1])
        por_conceitos = max(pontuacoes, key=lambda item: item[2])
        saida.append((
            pergunta["id"],
            por_palavras[0] if por_palavras[1] else "—",
            por_conceitos[0] if por_conceitos[2] == len(conceitos) else "—",
            pergunta["evidencia"] or "—",
        ))
    return saida


def bibliotecas(escolas):
    """Obtém a proporção observada e limites sob duas suposições sobre ausências."""
    saida = {}
    for localizacao in ("Urbana", "Rural"):
        grupo = [e["biblioteca_funciona"] for e in escolas if e["localizacao"] == localizacao]
        sim = grupo.count("sim")
        nao = grupo.count("não")
        faltam = grupo.count("")
        total = len(grupo)
        if sim + nao + faltam != total:
            raise ValueError("Categoria de resposta fora do dicionário.")
        saida[localizacao] = (sim, nao, faltam, sim / (sim + nao), sim / total, (sim + faltam) / total)
    return saida


def visitas_pareadas(registros, meses_de_interesse):
    """Compara grupos de meses usando calendário comum entre os anos por atrativo."""
    por_atrativo = defaultdict(dict)
    for registro in registros:
        por_atrativo[registro["atrativo"]][int(registro["ano"]), int(registro["mes"])] = (
            int(registro["visitas"]) if registro["visitas"] != "" else None
        )
    saida = []
    for atrativo, visitas in por_atrativo.items():
        anos = sorted({ano for ano, _ in visitas})
        comuns = {
            mes for mes in range(1, 13)
            if all(visitas.get((ano, mes)) is not None for ano in anos)
        }
        selecionados = sorted(comuns & set(meses_de_interesse))
        restantes = sorted(comuns - set(meses_de_interesse))
        for ano in anos:
            saida.append((atrativo, ano, len(selecionados),
                          mean(visitas[ano, mes] for mes in selecionados), len(restantes),
                          mean(visitas[ano, mes] for mes in restantes)))
    return saida


def totais_regionais(registros):
    """Soma as visitas apenas quando todos os atrativos têm registro no mês."""
    atrativos = {r["atrativo"] for r in registros}
    por_mes = defaultdict(dict)
    for registro in registros:
        if registro["visitas"] != "":
            por_mes[registro["ano"], registro["mes"]][registro["atrativo"]] = int(registro["visitas"])
    return [
        {"atrativo": "Total regional", "ano": ano, "mes": mes, "visitas": str(sum(valores.values()))}
        for (ano, mes), valores in sorted(por_mes.items())
        if valores.keys() == atrativos
    ]


def grafico_visitas(registros, destino=None):
    """Desenha meses consecutivos sem interpolar registros ausentes."""
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MaxNLocator

    figura, paineis = plt.subplots(1, 2, figsize=(9, 3.4), layout="constrained", sharey=True)
    for eixo, atrativo in zip(paineis, ("Mirante", "Museu")):
        for ano, estilo, cor in (("2023", "o-", "#275876"), ("2024", "s--", "#a74427")):
            dados = sorted(
                (int(r["mes"]), int(r["visitas"]) if r["visitas"] != "" else float("nan"))
                for r in registros if r["atrativo"] == atrativo and r["ano"] == ano
            )
            meses, valores = zip(*dados)
            eixo.plot(meses, valores, estilo, label=ano, color=cor, markersize=4)
        eixo.set(title=atrativo, xlabel="Mês", xticks=range(1, 13), ylim=(-10, 220))
        eixo.yaxis.set_major_locator(MaxNLocator(5))
        eixo.axhline(0, color="#77858b", linewidth=0.8)
        eixo.legend(loc="upper right", frameon=False)
    paineis[0].set_ylabel("Visitas registradas")
    if destino is not None:
        figura.savefig(destino, dpi=180)
    return figura


def frequencias_imprensa(documentos, alvo, jornais=None):
    """Conta a forma exata e a divide pelo volume de palavras por período."""
    por_periodo = defaultdict(lambda: [0, 0, 0])
    for documento in documentos:
        if jornais is not None and documento["jornal"] not in jornais:
            continue
        tokens = palavras(documento["texto"])
        totais = por_periodo[documento["periodo"]]
        totais[0] += 1
        totais[1] += len(tokens)
        totais[2] += tokens.count(alvo.casefold())
    return {
        periodo: (n, volume, contagem, 1000 * contagem / volume)
        for periodo, (n, volume, contagem) in por_periodo.items()
    }


def prever_admissoes(registros, inicio_teste, atualizar=False):
    """Compara a regressão sazonal, com ajuste fixo ou expansão mensal do treino."""
    import numpy as np

    valores = {r["mes"]: int(r["admissoes"]) for r in registros}
    pares = []
    for mes, observado in sorted(valores.items()):
        ano, numero = mes.split("-")
        anterior = f"{int(ano) - 1}-{numero}"
        if anterior in valores:
            pares.append((mes, valores[anterior], observado))

    treino = [(lag, atual) for mes, lag, atual in pares if mes < inicio_teste]
    n_inicial = len(treino)

    def ajustar():
        preditores = [[1, lag] for lag, _ in treino]
        resposta = [atual for _, atual in treino]
        return np.linalg.lstsq(preditores, resposta, rcond=None)[0]

    intercepto, inclinacao = ajustar()
    teste = []
    for mes, lag, atual in pares:
        if mes >= inicio_teste:
            estimado = float(intercepto + inclinacao * lag)
            teste.append((mes, atual, lag, estimado, abs(atual - lag), abs(atual - estimado)))
            if atualizar:
                treino.append((lag, atual))
                intercepto, inclinacao = ajustar()
    mae_sazonal = mean(r[4] for r in teste)
    mae_regressao = mean(r[5] for r in teste)
    return n_inicial, teste, mae_sazonal, mae_regressao


def grafico_previsoes(teste_fixo, teste_crescente, mes_destaque, destino=None):
    """Coloca observações e as três previsões na mesma escala."""
    import matplotlib.pyplot as plt

    meses, observado, sazonal, fixo, _, _ = zip(*teste_fixo)
    crescente = [linha[3] for linha in teste_crescente]
    figura, eixo = plt.subplots(figsize=(8, 3.8), layout="constrained")
    destaque = meses.index(mes_destaque)
    eixo.axvspan(destaque - 0.25, destaque + 0.25, color="#e4dac4", label=f"Destaque: {mes_destaque}")
    eixo.plot(observado, "o-", color="#172a35", label="Observado")
    eixo.plot(sazonal, "^--", color="#98512b", label="Regra sazonal")
    eixo.plot(fixo, "s-.", color="#225b85", label="Regressão fixa")
    eixo.plot(crescente, "x:", color="#52662d", label="Janela crescente")
    eixo.set(xticks=range(len(meses)), xticklabels=[mes[-2:] for mes in meses],
             xlabel=f"Mês de {meses[0][:4]}", ylabel="Admissões")
    eixo.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.26))
    if destino is not None:
        figura.savefig(destino, dpi=180)
    return figura


def participacao_por_bairro(respostas):
    """Conta participação por vínculo associativo, no total e em cada bairro."""
    contagens = defaultdict(lambda: [0, 0])
    for resposta in respostas:
        membro = resposta["membro_associacao"]
        participou = resposta["participou_reuniao"] == "sim"
        for recorte in ("Todos", resposta["bairro"]):
            contagem = contagens[recorte, membro]
            contagem[0] += int(participou)
            contagem[1] += 1
    return {grupo: tuple(contagem) for grupo, contagem in contagens.items()}
