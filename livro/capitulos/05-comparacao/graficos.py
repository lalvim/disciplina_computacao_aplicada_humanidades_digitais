"""Figuras calculadas para o capítulo de comparações."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np
import pandas as pd


AZUL = "#17324d"
VERDE = "#256b6b"
TERRACOTA = "#a44f32"

plt.rcParams.update({
    "svg.fonttype": "none",
    "svg.hashsalt": "capitulo-05",
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def _salvar(figura, destino, nome):
    destino.mkdir(parents=True, exist_ok=True)
    figura.savefig(destino / nome, bbox_inches="tight", metadata={"Date": None})
    plt.close(figura)


def plotar_grupos(dados, resumo, destino):
    figura, eixo = plt.subplots(figsize=(8, 2.9))
    for altura, (nome, marcador, cor) in enumerate([
        ("Interior", "s", TERRACOTA), ("Capital", "o", VERDE),
    ]):
        fichas = dados.loc[dados["local"].eq(nome)].dropna(subset=["palavras"])
        deslocamentos = np.resize([-0.12, 0, 0.12], len(fichas))
        eixo.scatter(fichas["palavras"], altura + deslocamentos,
                     marker=marcador, color=cor, s=42, alpha=0.8)
        media = resumo.at[nome, "media"]
        eixo.vlines(media, altura - 0.24, altura + 0.24,
                    color=AZUL, linestyle="--", linewidth=1.8)
        eixo.text(media, altura + 0.28, f"Média {media:.2f}".replace(".", ","),
                  ha="center", va="bottom", color=AZUL)
        for (id_documento, palavras), dy in zip(
            fichas[["id_documento", "palavras"]].itertuples(index=False, name=None),
            deslocamentos,
        ):
            if id_documento == "D023":
                eixo.annotate(id_documento, (palavras, altura + dy),
                              xytext=(-8, 8), textcoords="offset points", ha="right")
    eixo.set(xlabel="Palavras por documento", ylim=(-0.42, 1.6),
             yticks=[0, 1], yticklabels=["Interior", "Capital"])
    eixo.set_xlim(left=0)
    _salvar(figura, destino, "extensoes-grupos.svg")


def plotar_simulacao(valores, observado, destino, dados, nome,
                     *, intervalo=None, bilateral=False):
    contagens, limites = np.histogram(valores, bins=24)
    pd.DataFrame({
        "limite_inferior": limites[:-1],
        "limite_superior": limites[1:],
        "repeticoes": contagens,
    }).to_csv(dados / f"faixas-{nome}.csv", index=False)

    figura, eixo = plt.subplots(figsize=(8, 3.6))
    eixo.bar(limites[:-1], contagens, width=np.diff(limites), align="edge",
             color="#d8ebe7", edgecolor=VERDE, linewidth=0.7)
    eixo.axvline(observado, color=TERRACOTA, linewidth=2, label="Diferença observada")
    eixo.axvline(0, color=AZUL, linestyle=":", label="Diferença zero")
    if intervalo is not None:
        eixo.axvspan(*intervalo, color=AZUL, alpha=0.10, label="Intervalo percentil")
    if bilateral:
        corte = abs(observado)
        eixo.axvline(-observado, color=TERRACOTA, linestyle="--",
                     linewidth=1.6, label="Limiar na outra cauda")
        esquerda, direita = min(limites[0], -corte), max(limites[-1], corte)
        eixo.axvspan(esquerda, -corte, color=TERRACOTA, alpha=0.13, label="Caudas")
        eixo.axvspan(corte, direita, color=TERRACOTA, alpha=0.13)
    eixo.set(xlabel="Diferença de médias em palavras por documento",
             ylabel="Repetições por faixa")
    eixo.yaxis.set_major_locator(MaxNLocator(integer=True))
    eixo.legend(frameon=False, loc="lower left", bbox_to_anchor=(0, 1.01),
                ncol=2, borderaxespad=0)
    _salvar(figura, destino, f"{nome}.svg")


def plotar_matriz(contagens, destino):
    figura, eixo = plt.subplots(figsize=(5.5, 3.8), layout="constrained")
    cores = eixo.imshow(contagens, cmap="Blues", vmin=0, interpolation="nearest")
    for i, linha in enumerate(contagens.itertuples(index=False, name=None)):
        for j, valor in enumerate(linha):
            cor = "white" if cores.norm(valor) > 0.70 else "#131313"
            eixo.text(j, i, str(valor), ha="center", va="center", color=cor)
    eixo.set(xticks=range(len(contagens.columns)), xticklabels=contagens.columns,
             yticks=range(len(contagens.index)), yticklabels=contagens.index,
             xlabel="Termo normalizado", ylabel="Documento")
    _salvar(figura, destino, "matriz-contagens.svg")
