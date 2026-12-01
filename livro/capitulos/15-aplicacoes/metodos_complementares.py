"""Análises da primeira ampliação, executáveis com os dados do livro."""

from collections import Counter
from pathlib import Path
from random import Random

import numpy as np

from analises import ler_csv

PASTA = Path(__file__).resolve().parent
ESTRATOS = ("Urbana", "Rural")


def sorteios_escolas(semente=42):
    """Compara uma seleção de 24 escolas no cadastro inteiro com 12 por localização."""
    quadro = ler_csv("cadastro-amostragem")
    simples = Random(semente).sample(quadro, 24)
    rng = Random(semente)
    estratificada = [
        escola
        for local in ESTRATOS
        for escola in rng.sample([row for row in quadro if row["localizacao"] == local], 12)
    ]
    return quadro, simples, estratificada


def perfil_resposta_escolas(semente=42):
    """Reconcilia o sorteio estratificado com as respostas e calcula os pesos."""
    quadro, _, estratificada = sorteios_escolas(semente)
    respostas = {row["id_escola"]: row for row in ler_csv("respostas-amostragem")}
    if respostas.keys() != {row["id_escola"] for row in estratificada}:
        raise ValueError("Os registros de resposta devem corresponder à amostra original.")

    populacao = Counter(row["localizacao"] for row in quadro)
    resumo = {}
    for local in ESTRATOS:
        convidados = [respostas[row["id_escola"]] for row in estratificada
                      if row["localizacao"] == local]
        respondentes = [row for row in convidados if row["respondeu_questionario"] == "sim"]
        valores = Counter(row["biblioteca_funciona"] for row in respondentes)
        resumo[local] = {
            "populacao": populacao[local],
            "convidadas": len(convidados),
            "respondentes": len(respondentes),
            "sim": valores["sim"],
            "nao": valores["não"],
            "item_ausente": valores[""],
            "peso_desenho": populacao[local] / len(convidados),
            "peso_ajustado": populacao[local] / len(respondentes),
        }
    return resumo


def cenarios_bibliotecas(perfil, repeticoes=1000, semente=42):
    """Mantém a não resposta da unidade separada da imputação do item."""
    rng = np.random.default_rng(semente)
    conhecidas = sum(g["sim"] + g["nao"] for g in perfil.values())
    proporcao_bruta = sum(g["sim"] for g in perfil.values()) / conhecidas
    pesos = sum(g["populacao"] for g in perfil.values())
    pontos, inferiores, superiores = [], [], []
    sorteadas = np.zeros(repeticoes)
    for grupo in perfil.values():
        observado = grupo["sim"] / (grupo["sim"] + grupo["nao"])
        peso = grupo["peso_ajustado"]
        inferiores.append(peso * grupo["sim"])
        superiores.append(peso * (grupo["sim"] + grupo["item_ausente"]))
        pontos.append(grupo["populacao"] * observado)
        preenchidas = rng.binomial(grupo["item_ausente"], observado, size=repeticoes)
        sorteadas += peso * (grupo["sim"] + preenchidas)
    return {
        "casos completos sem peso": proporcao_bruta,
        "composição por estrato": sum(pontos) / pesos,
        "limites dos cenários para o item": (sum(inferiores) / pesos, sum(superiores) / pesos),
        "média das imputações": float(np.mean(sorteadas / pesos)),
        "percentis das imputações": tuple(float(p) for p in np.quantile(sorteadas / pesos, [.025, .975])),
    }


def validar_textos_por_molde():
    """Compara partições com a mesma população de desenvolvimento e um teste final."""
    import pandas as pd
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import average_precision_score, brier_score_loss, f1_score
    from sklearn.model_selection import StratifiedGroupKFold, StratifiedKFold, cross_val_predict
    from sklearn.pipeline import make_pipeline

    arquivo = PASTA.parent / "08-classificacao" / "dados" / "documentos_classificacao.csv"
    dados = pd.read_csv(arquivo)
    dados["molde"] = (
        dados["texto"].str.replace(r"\s+(salubridade pública|serviço sanitário)(?= registro)", "", regex=True)
        .str.replace(r" registro \d+$", "", regex=True)
    )
    dados["classe"] = dados["classe_alvo"].eq("relevante").astype(int)
    reservados = {"biblioteca recebe coleção de romances e periódicos",
                  "hospital debate prevenção e cuidado coletivo"}
    antigo = dados["periodo"].eq("1890–1899")
    reservado = dados["molde"].isin(reservados)
    desenvolvimento = dados.loc[antigo & ~reservado]
    novos = dados.loc[~antigo & reservado]
    recorrentes = dados.loc[~antigo & ~reservado]
    x, y = desenvolvimento["molde"], desenvolvimento["classe"]
    modelo = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000))
    particoes = {
        "Aleatória": list(StratifiedKFold(4, shuffle=True, random_state=42).split(x, y)),
        "Agrupada": list(StratifiedGroupKFold(4, shuffle=True, random_state=42).split(x, y, x)),
    }
    metricas = []
    for nome, cortes in particoes.items():
        compartilhados = [len(set(x.iloc[treino]) & set(x.iloc[validacao]))
                           for treino, validacao in cortes]
        assert nome != "Agrupada" or not any(compartilhados)
        p = cross_val_predict(modelo, x, y, cv=cortes, method="predict_proba")[:, 1]
        metricas.append((nome, len(y), sum(compartilhados) / len(cortes),
                         f1_score(y, p >= .5, zero_division=0), average_precision_score(y, p),
                         brier_score_loss(y, p)))
    assert set(novos["molde"]).isdisjoint(x)
    assert set(recorrentes["molde"]).issubset(x)
    modelo.fit(x, y)
    predicoes = {}
    for nome, teste in (("Recentes, molde conhecido", recorrentes), ("Recentes, molde novo", novos)):
        observado = teste["classe"].to_numpy()
        p = modelo.predict_proba(teste["molde"])[:, 1]
        predicoes[nome] = (observado, p)
        metricas.append((nome, len(teste), None, f1_score(observado, p >= .5, zero_division=0),
                         average_precision_score(observado, p), brier_score_loss(observado, p)))
    return metricas, predicoes


def diagnosticar_probabilidades(predicoes):
    """Desenha curvas precisão–revocação e calibração nos recortes reservados."""
    import matplotlib.pyplot as plt
    from sklearn.metrics import precision_recall_curve

    figura, (ranking, calibracao) = plt.subplots(1, 2, figsize=(8.8, 3.9), layout="constrained")
    faixas = np.linspace(0, 1, 6)
    for (nome, (real, p)), cor, marcador, traco in zip(
        predicoes.items(), ("#326780", "#a94429"), ("o", "s"), ("-", "--")
    ):
        precisao, revocacao, _ = precision_recall_curve(real, p)
        rotulo = "Molde conhecido" if "conhecido" in nome else "Molde novo"
        ranking.step(revocacao, precisao, where="post", color=cor, linestyle=traco, label=rotulo)
        indices = np.digitize(p, faixas[1:-1])
        presentes = sorted(set(indices))
        calibracao.plot([p[indices == i].mean() for i in presentes],
                        [real[indices == i].mean() for i in presentes],
                        color=cor, marker=marcador, linestyle=traco, label=rotulo)
    for eixo in (ranking, calibracao):
        eixo.set(xlim=(-.02, 1.02), ylim=(-.02, 1.02))
        eixo.grid(alpha=.2)
    ranking.set(title="Precisão e revocação", xlabel="Revocação", ylabel="Precisão")
    ranking.legend(loc="lower left", fontsize=8)
    calibracao.plot([0, 1], [0, 1], ":", color="#545454", label="Calibração ideal")
    calibracao.set(title="Calibração por faixas", xlabel="Probabilidade média prevista",
                   ylabel="Proporção observada")
    calibracao.legend(loc="lower right", fontsize=8)
    return figura
