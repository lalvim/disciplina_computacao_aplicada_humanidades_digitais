"""Moran em uma malha municipal e STL em uma série didática mensal."""

from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
from statsmodels.stats.multitest import multipletests
from statsmodels.tsa.seasonal import STL

PASTA = Path(__file__).resolve().parent


def ler_municipios():
    malha = gpd.read_file(PASTA / "dados/rj-malha-ibge.geojson").to_crs(31983)
    indicador = pd.read_csv(PASTA / "dados/rj-indicador-simulado.csv", dtype={"codarea": str})
    mapa = malha.merge(indicador, on="codarea", how="outer", validate="one_to_one", indicator=True)
    if not mapa["_merge"].eq("both").all() or not mapa.is_valid.all():
        raise ValueError("Confira as chaves e a validade das geometrias.")
    return mapa.sort_values("codarea").reset_index(drop=True)


def vizinhancas(mapa):
    geometrias = mapa.geometry
    contiguidade = np.zeros((len(mapa), len(mapa)), dtype=bool)
    for i, j in geometrias.sindex.query(geometrias, predicate="intersects").T:
        if i < j and geometrias.iloc[i].boundary.intersection(geometrias.iloc[j].boundary).length > 0:
            contiguidade[i, j] = contiguidade[j, i] = True
    centros = np.column_stack((geometrias.centroid.x, geometrias.centroid.y))
    distancia = cdist(centros, centros)
    np.fill_diagonal(distancia, np.inf)
    proximidade = np.zeros_like(contiguidade)
    proximidade[np.arange(len(mapa))[:, None], np.argsort(distancia, axis=1, kind="stable")[:, :4]] = True
    return {"Contiguidade por divisa": contiguidade, "Quatro centroides mais próximos": proximidade}


def moran_global(valores, adjacencia, repeticoes=999, semente=42):
    rng = np.random.default_rng(semente)
    z = valores - valores.mean()
    graus = adjacencia.sum(axis=1, keepdims=True)
    pesos = adjacencia / np.maximum(graus, 1)
    escala = len(z) / (pesos.sum() * (z @ z))
    observado = escala * (z @ pesos @ z)
    permutados = rng.permuted(np.broadcast_to(z, (repeticoes, len(z))), axis=1)
    referencia = escala * np.einsum("bi,ij,bj->b", permutados, pesos, permutados, optimize=True)
    p = (1 + np.count_nonzero(referencia >= observado)) / (repeticoes + 1)
    return observado, p


def moran_local(valores, adjacencia, repeticoes=4999, semente=42):
    """Teste condicional bilateral, com o valor do município fixo e correção de Holm."""
    rng = np.random.default_rng(semente)
    z = (valores - valores.mean()) / valores.std(ddof=0)
    linhas = []
    for i, vizinhos in enumerate(adjacencia):
        k = int(vizinhos.sum())
        if k == 0:
            linhas.append((np.nan, 1.0, "Sem vizinhos"))
            continue
        defasagem = z[vizinhos].mean()
        observado = z[i] * defasagem
        outros = np.delete(z, i)
        centro = z[i] * outros.mean()
        sorteados = rng.permuted(np.broadcast_to(outros, (repeticoes, len(outros))), axis=1)[:, :k]
        nulos = z[i] * sorteados.mean(axis=1)
        p = (1 + np.count_nonzero(abs(nulos - centro) >= abs(observado - centro) - 1e-12)) / (repeticoes + 1)
        quadrante = ("Alto" if z[i] >= 0 else "Baixo") + "–" + ("alto" if defasagem >= 0 else "baixo")
        linhas.append((observado, p, quadrante))
    locais = pd.DataFrame(linhas, columns=["I local", "p bruto", "quadrante"])
    locais["p Holm"] = multipletests(locais["p bruto"], method="holm")[1]
    return locais


def figura_moran(mapa, vizinhanca):
    fig, (ax_mapa, ax_lag) = plt.subplots(1, 2, figsize=(9.2, 4.2), layout="constrained")
    mapa.plot(column="indice_simulado", ax=ax_mapa, cmap="cividis", legend=True, linewidth=.3,
              edgecolor="white", legend_kwds={"label": "Índice simulado", "shrink": .76})
    ax_mapa.set_title("Índice por município")
    ax_mapa.set_axis_off()
    z = mapa["indice_simulado"].to_numpy()
    z = (z - z.mean()) / z.std()
    graus = vizinhanca.sum(axis=1)
    validos = graus > 0
    lag = (vizinhanca @ z)[validos] / graus[validos]
    ax_lag.scatter(z[validos], lag, color="#32667a", s=16, alpha=.78)
    ax_lag.axhline(0, color=".55", linestyle="--", linewidth=.8)
    ax_lag.axvline(0, color=".55", linestyle="--", linewidth=.8)
    ax_lag.set(title="Vizinhança por divisa", xlabel="Índice municipal padronizado",
               ylabel="Média padronizada dos vizinhos")
    return fig


def decompor_admissoes():
    arquivo = PASTA.parent / "15-aplicacoes" / "dados/economia.csv"
    dados = pd.read_csv(arquivo, parse_dates=["mes"]).set_index("mes").asfreq("MS")
    y = dados["admissoes"]
    if y.isna().any():
        raise ValueError("A decomposição do exercício requer uma série mensal sem lacunas.")
    regular = STL(y, period=12, seasonal=13).fit()
    robusta = STL(y, period=12, seasonal=13, robust=True).fit()
    componentes = pd.DataFrame({"observado": y, "tendência": robusta.trend,
                                "sazonal": robusta.seasonal, "resíduo robusto": robusta.resid,
                                "resíduo comum": regular.resid})
    return componentes


def figura_stl(componentes):
    fig, eixos = plt.subplots(4, 1, sharex=True, figsize=(8.6, 6.0), layout="constrained")
    for ax, coluna, cor in zip(eixos, ("observado", "tendência", "sazonal", "resíduo robusto"),
                              ("#285a71", "#285a71", "#607547", "#92503b")):
        ax.plot(componentes.index, componentes[coluna], color=cor, linewidth=1.5)
        ax.axvline(pd.Timestamp("2021-05-01"), color=".4", linestyle=":", linewidth=1)
        ax.set_ylabel(coluna.title())
        ax.grid(alpha=.15)
    eixos[-1].set_xlabel("Mês (admissões fictícias)")
    return fig
