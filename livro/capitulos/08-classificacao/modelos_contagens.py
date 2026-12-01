"""Ajustes e recortes de teste do exemplo de bibliotecas."""

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.stats import nbinom, poisson

DADOS = Path(__file__).resolve().parent / "dados"


def ler_bibliotecas():
    return pd.read_csv(DADOS / "bibliotecas-mensais.csv")


def comparar_contagens(dados):
    treino = dados.loc[dados["mes"] <= 9]
    teste = dados.loc[dados["mes"] > 9]
    formula = "visitas ~ oficina"
    poisson_ajuste = smf.glm(formula, treino, family=sm.families.Poisson(),
                             exposure=treino["horas"]).fit()
    nb_ajuste = smf.negativebinomial(formula, treino, exposure=treino["horas"]).fit(disp=False)
    if not nb_ajuste.mle_retvals["converged"]:
        raise RuntimeError("O ajuste binomial negativo não convergiu.")
    mu_p = poisson_ajuste.predict(teste, exposure=teste["horas"])
    mu_nb = nb_ajuste.predict(teste, exposure=teste["horas"])
    alpha = nb_ajuste.params["alpha"]
    r = 1 / alpha
    y = teste["visitas"]
    comparacao = pd.DataFrame([
        ("Poisson", np.exp(poisson_ajuste.params["oficina"]), abs(y-mu_p).mean(),
         -poisson.logpmf(y, mu_p).mean()),
        ("Binomial negativa", np.exp(nb_ajuste.params["oficina"]), abs(y-mu_nb).mean(),
         -nbinom.logpmf(y, r, r/(r+mu_nb)).mean()),
    ], columns=["modelo", "razão de taxas", "MAE", "-log p médio"])
    dispersao = (poisson_ajuste.resid_pearson**2).sum() / poisson_ajuste.df_resid
    return comparacao, dispersao, alpha


def comparar_grupos(dados):
    reserva = {"B03", "B07", "B11", "B15", "B18"}
    conhecida = ~dados["biblioteca"].isin(reserva)
    treino = dados.loc[conhecida & (dados["mes"] <= 9)]
    formula = "duracao_media ~ oficina"
    comum = smf.ols(formula, treino).fit()
    misto = smf.mixedlm(formula, treino, groups=treino["biblioteca"]).fit(method="lbfgs")
    if not misto.converged:
        raise RuntimeError("O ajuste com interceptos por biblioteca não convergiu.")
    desvios = {grupo: valor.iloc[0] for grupo, valor in misto.random_effects.items()}
    linhas = []
    for rotulo, mascara in (("Bibliotecas conhecidas", conhecida), ("Bibliotecas novas", ~conhecida)):
        teste = dados.loc[mascara & (dados["mes"] > 9)]
        y = teste["duracao_media"]
        previsao = misto.predict(teste) + teste["biblioteca"].map(desvios).fillna(0)
        linhas.append((rotulo, len(teste), abs(y-comum.predict(teste)).mean(), abs(y-previsao).mean()))
    return pd.DataFrame(linhas, columns=["recorte", "meses", "MAE do ajuste comum", "MAE multinível"]), desvios
