"""Gera as figuras do Capítulo 4 a partir dos valores calculados no texto."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


AZUL = "#17324d"
VERDE = "#256b6b"
TERRACOTA = "#a44f32"
AMEIXA = "#69445f"


def gerar_figuras(destino, dados, temas, resumo, faixas, densidades,
                  anual, termos, diversidade, tamanho_comum):
    destino.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "svg.fonttype": "none",
        "svg.hashsalt": "capitulo-04",
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    def salvar(figura, nome):
        figura.savefig(destino / nome, bbox_inches="tight", metadata={"Date": None})
        plt.close(figura)

    extremo = next(dados.loc[dados["id_documento"].eq("D023")].itertuples(), None)
    figura, eixo = plt.subplots(figsize=(8, 2))
    eixo.scatter(dados["palavras"], [0] * len(dados), color=VERDE, alpha=0.72, s=38)
    for campo, nome, cor, estilo in [
        ("media", "Média", TERRACOTA, "--"), ("mediana", "Mediana", AMEIXA, ":")
    ]:
        valor = resumo[campo]
        rotulo = f"{nome} {valor:.2f}".replace(".", ",")
        eixo.axvline(valor, color=cor, linestyle=estilo, linewidth=2, label=rotulo)
    if extremo is not None:
        eixo.annotate("D023", (extremo.palavras, 0), xytext=(-15, 12), textcoords="offset points")
    eixo.set(xlabel="Palavras por documento", yticks=[])
    eixo.spines["left"].set_visible(False)
    eixo.set_xlim(left=0)
    eixo.legend(loc="upper right", frameon=False)
    salvar(figura, "centro.svg")

    figura, eixos = plt.subplots(1, 2, figsize=(9, 3.3), sharex=True, sharey=True)
    for eixo, coluna, titulo in [
        (eixos[0], "ttr", "Trecho completo"),
        (eixos[1], "ttr_padronizada", f"Primeiros {tamanho_comum} tokens"),
    ]:
        eixo.scatter(diversidade["tokens"], diversidade[coluna], color=VERDE, alpha=0.72)
        eixo.set(title=titulo, xlabel="Tokens no trecho completo", ylim=(0, 1))
        eixo.yaxis.set_major_locator(MultipleLocator(0.2))
    eixos[0].set_ylabel("Razão forma–token")
    salvar(figura, "ttr.svg")

    figura, eixo = plt.subplots(figsize=(6.7, 3.2))
    barras = eixo.bar(temas.index, temas["documentos"], color=VERDE)
    eixo.bar_label(barras, padding=3)
    eixo.set(xlabel="Tema atribuído", ylabel="Documentos", ylim=(0, temas["documentos"].max() + 1))
    eixo.yaxis.set_major_locator(MultipleLocator(2))
    salvar(figura, "barras-temas.svg")

    figura, (histograma, caixa) = plt.subplots(
        2, 1, figsize=(8.5, 4.6), sharex=True,
        gridspec_kw={"height_ratios": [3, 1]}, layout="constrained",
    )
    larguras = [b - a for a, b in zip(faixas, faixas[1:])]
    histograma.bar(faixas[:-1], densidades, width=larguras, align="edge",
                   color="#d8ebe7", edgecolor=AZUL)
    histograma.set_ylabel("Documentos por 100\npalavras de faixa")
    histograma.yaxis.set_major_locator(MultipleLocator(1))
    caixa.boxplot(dados["palavras"], vert=False, whis=1.5,
                 medianprops={"color": AMEIXA, "linewidth": 2},
                 flierprops={"marker": "D", "markeredgecolor": TERRACOTA})
    if extremo is not None:
        caixa.annotate("D023", (extremo.palavras, 1), xytext=(0, 13),
                       textcoords="offset points", ha="center")
    caixa.set(xlabel="Palavras por documento", xticks=faixas, yticks=[], xlim=(0, faixas[-1]))
    caixa.spines["left"].set_visible(False)
    salvar(figura, "histograma-boxplot.svg")

    figura, eixo = plt.subplots(figsize=(7.4, 4.1))
    for genero, forma, cor in [
        ("editorial", "o", AZUL), ("notícia", "s", TERRACOTA), ("carta", "^", VERDE)
    ]:
        grupo = dados.loc[dados["genero"].eq(genero)]
        eixo.scatter(grupo["paginas"], grupo["palavras"], label=genero,
                     marker=forma, color=cor, alpha=0.8)
    if extremo is not None:
        eixo.annotate("D023", (extremo.paginas, extremo.palavras), xytext=(-8, 0),
                      textcoords="offset points", ha="right")
    eixo.set(xlabel="Páginas por documento", ylabel="Palavras por documento",
             xticks=sorted(dados["paginas"].unique()), ylim=(0, 2250))
    eixo.legend(frameon=False)
    salvar(figura, "dispersao.svg")

    figura, eixo = plt.subplots(figsize=(8.5, 4.1))
    eixo.scatter(dados["ano"], dados["palavras"], marker="x", color=AZUL, label="Documento")
    eixo.plot(anual.index, anual["media"], marker="o", linewidth=1.6,
              color=TERRACOTA, label="Média anual")
    if extremo is not None:
        eixo.annotate("D023", (extremo.ano, extremo.palavras), xytext=(-6, 5),
                       textcoords="offset points", ha="right")
    eixo.set(xlabel="Ano atribuído", ylabel="Palavras por documento",
             xticks=anual.index.tolist(), ylim=(0, 2250))
    eixo.legend(frameon=False)
    salvar(figura, "serie-temporal.svg")

    figura, eixo = plt.subplots(figsize=(7, 4.1))
    barras = eixo.barh(termos["termo"], termos["contagem"], color=AMEIXA)
    eixo.invert_yaxis()
    eixo.bar_label(barras, padding=3)
    eixo.set(xlabel="Ocorrências", xlim=(0, termos["contagem"].max() * 1.15))
    salvar(figura, "barras-termos.svg")
