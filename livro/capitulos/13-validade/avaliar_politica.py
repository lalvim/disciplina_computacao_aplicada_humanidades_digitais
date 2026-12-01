"""Exercício de diferenças em diferenças com duas redes de bibliotecas."""

from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

DADOS = Path(__file__).resolve().parent / "dados"
INICIO = pd.Timestamp("2024-05-01")
TRATADA = "Com ampliação"
COMPARACAO = "Sem ampliação"


def avaliar_ampliacao():
    dados = pd.read_csv(DADOS / "bibliotecas-politica.csv", parse_dates=["mes"])
    painel = dados.pivot(index="biblioteca", columns="mes", values="visitas")
    if painel.isna().any().any() or dados.groupby("biblioteca")["rede"].nunique().max() != 1:
        raise ValueError("Confira a cobertura mensal e a estabilidade do grupo.")
    mensal = dados.groupby(["mes", "rede"])["visitas"].mean().unstack("rede")
    anterior = mensal.index < INICIO
    hiato = mensal[TRATADA] - mensal[COMPARACAO]
    medias = pd.DataFrame({"Antes": mensal.loc[anterior].mean(),
                           "Depois": mensal.loc[~anterior].mean()})
    medias["Mudança"] = medias["Depois"] - medias["Antes"]
    did = medias.at[TRATADA, "Mudança"] - medias.at[COMPARACAO, "Mudança"]
    placebo = hiato.iloc[2:4].mean() - hiato.iloc[:2].mean()
    contrafactual = mensal[COMPARACAO] + hiato.loc[anterior].mean()
    return medias, did, placebo, mensal, contrafactual


def figura_did(mensal, contrafactual):
    figura, ax = plt.subplots(figsize=(8.0, 4.0), layout="constrained")
    estilos = [(TRATADA, "#2a6078", "o"), (COMPARACAO, "#9b4a34", "s")]
    for coluna, cor, marca in estilos:
        ax.plot(mensal.index, mensal[coluna], color=cor, marker=marca, label=coluna)
    periodo = contrafactual.index >= INICIO
    ax.plot(contrafactual.index[periodo], contrafactual[periodo], "--", color="#2a6078",
            label="Referência para a rede com ampliação")
    ax.axvline(INICIO, color=".45", linestyle=":", label="Início da política")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%m/%Y"))
    ax.set(xlabel="Mês", ylabel="Visitas por biblioteca (média)")
    ax.grid(axis="y", alpha=.18)
    ax.legend(loc="upper left", fontsize=8)
    return figura
