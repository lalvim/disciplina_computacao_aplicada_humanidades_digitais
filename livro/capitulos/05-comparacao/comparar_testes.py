"""Resultados por desenho para os dois conjuntos do laboratório de inferência."""

from pathlib import Path

import pandas as pd
from scipy.stats import fisher_exact, ttest_ind, ttest_rel
from scipy.stats.contingency import odds_ratio
from statsmodels.stats.multitest import multipletests

DADOS = Path(__file__).resolve().parent / "dados"


def comparar_salas():
    dados = pd.read_csv(DADOS / "medidas-inferencia.csv")
    guiada = dados.loc[dados["interface"].eq("Guiada")]
    simples = dados.loc[dados["interface"].eq("Simples")]
    colunas = ["leitura_min", "localizacao_min", "itens_localizados"]
    linhas = []
    for coluna in colunas:
        x, y = guiada[coluna], simples[coluna]
        teste = ttest_ind(x, y, equal_var=False)
        ic = teste.confidence_interval()
        linhas.append((coluna, x.mean() - y.mean(), ic.low, ic.high, teste.pvalue))
    medidas = pd.DataFrame(linhas, columns=["medida", "diferença", "IC inferior", "IC superior", "p"])
    medidas["p Holm"] = multipletests(medidas["p"], method="holm")[1]

    tabela = pd.crosstab(dados["interface"], dados["falha"], dropna=False).reindex(
        index=["Guiada", "Simples"], columns=["sim", "não"], fill_value=0
    )
    teste = fisher_exact(tabela, alternative="two-sided")
    razao = odds_ratio(tabela, kind="conditional")
    ic_razao = razao.confidence_interval()
    return medidas, tabela, (razao.statistic, ic_razao.low, ic_razao.high, teste.pvalue)


def comparar_pares():
    dados = pd.read_csv(DADOS / "medidas-pareadas.csv")
    if dados["id"].duplicated().any():
        raise ValueError("O desenho pede uma linha por participante.")
    x, y = dados["sessao_2_min"], dados["sessao_1_min"]
    teste = ttest_rel(x, y)
    ic = teste.confidence_interval()
    return len(dados), (x-y).mean(), ic.low, ic.high, teste.pvalue
