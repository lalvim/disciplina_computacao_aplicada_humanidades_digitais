"""Figuras calculadas para o capítulo de associação e grafos."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.patheffects as efeitos
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator
import networkx as nx


AZUL = "#17324d"
VERDE = "#256b6b"
TERRACOTA = "#a44f32"

plt.rcParams.update({
    "svg.fonttype": "none",
    "svg.hashsalt": "capitulo-06",
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def _salvar(figura, destino, nome):
    destino.mkdir(parents=True, exist_ok=True)
    figura.savefig(destino / nome, bbox_inches="tight", metadata={"Date": None})
    plt.close(figura)


def plotar_proporcoes(proporcoes, destino):
    figura, eixo = plt.subplots(figsize=(6.1, 3.4))
    barras = eixo.bar(proporcoes.index, 100 * proporcoes, color=VERDE, width=0.55)
    eixo.bar_label(barras, labels=[f"{100*p:.1f}%".replace(".", ",") for p in proporcoes],
                   padding=4)
    eixo.set(xlabel="Período atribuído", ylabel="Fichas com educação (%)", ylim=(0, 100))
    _salvar(figura, destino, "proporcoes.svg")


def plotar_dispersao(dados, coluna_x, coluna_y, destino):
    figura, eixo = plt.subplots(figsize=(7.5, 4.25))
    for local, marcador, cor in [("Capital", "o", TERRACOTA), ("Interior", "^", VERDE)]:
        grupo = dados.loc[dados["local"].eq(local)]
        eixo.scatter(grupo[coluna_x], grupo[coluna_y], label=local, marker=marcador,
                     color=cor, alpha=0.77, s=45)
    eixo.set(xlabel="Extensão do documento (palavras)", ylabel="Referências a instituições")
    eixo.yaxis.set_major_locator(MaxNLocator(integer=True))
    eixo.legend(frameon=False, loc="lower left", bbox_to_anchor=(0, 1), ncol=2, borderaxespad=0)
    _salvar(figura, destino, "dispersao.svg")


def plotar_grafo(grafo, metricas, destino):
    figura, eixo = plt.subplots(figsize=(8.6, 6.0))
    posicoes = nx.spring_layout(grafo, seed=2026, weight="peso")
    nx.draw_networkx_edges(
        grafo, posicoes, ax=eixo, edge_color="#7b8995", alpha=0.56,
        width=[0.65 + d["peso"] * 0.65 for _, _, d in grafo.edges(data=True)],
    )
    chaves = []
    cores = [VERDE, TERRACOTA, "#67518b", "#8a601b"]
    formas = ["o", "s", "^", "D"]
    for comunidade, grupo in metricas.groupby("comunidade"):
        cor = cores[(comunidade - 1) % len(cores)]
        forma = formas[(comunidade - 1) % len(formas)]
        nx.draw_networkx_nodes(
            grafo, posicoes, nodelist=grupo.index.tolist(), node_shape=forma,
            node_size=(160 + grupo["forca"] * 28).tolist(),
            node_color=cor, edgecolors=AZUL, linewidths=0.9, ax=eixo,
        )
        chaves.append(Line2D([], [], marker=forma, color=cor, linestyle="none",
                             label=f"Comunidade {comunidade}"))
    for no, (x, y) in posicoes.items():
        eixo.annotate(no, (x, y), xytext=(0, 11), textcoords="offset points",
                      ha="center", color=AZUL, fontsize=10, fontweight="medium",
                      path_effects=[efeitos.withStroke(linewidth=3, foreground="white")])
    eixo.margins(0.16)
    eixo.set_axis_off()
    eixo.legend(handles=chaves, frameon=False, loc="upper center", ncol=len(chaves))
    _salvar(figura, destino, "grafo-coocorrencia.svg")
