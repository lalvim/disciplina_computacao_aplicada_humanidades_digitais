"""Compara LDA e grupos de embeddings e avalia uma projeção dos vetores."""

from hashlib import sha256
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import KMeans
from sklearn.decomposition import LatentDirichletAllocation, PCA
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import adjusted_rand_score, pairwise_distances
from sklearn.preprocessing import normalize

DADOS = Path(__file__).resolve().parent / "dados"


def ler_trechos():
    dados = pd.read_csv(DADOS / "documentos_temas.csv").set_index("id_documento")
    dados["trecho"] = dados["texto"].str.replace(r" registro [0-9]+$", "", regex=True)
    return dados


def gerar_vetores(trechos, caminho_modelo):
    from llama_cpp import LLAMA_POOLING_TYPE_LAST, Llama

    modelo = Llama(model_path=str(caminho_modelo), embedding=True, n_ctx=2048,
                   pooling_type=LLAMA_POOLING_TYPE_LAST, n_threads=2, verbose=False)
    unicos = list(dict.fromkeys(trechos))
    resultado = [modelo.embed(texto, normalize=True, truncate=False) for texto in unicos]
    por_texto = dict(zip(unicos, resultado, strict=True))
    return np.asarray([por_texto[t] for t in trechos], dtype=np.float32)


def hash_trechos(trechos):
    return np.array([sha256(texto.encode("utf8")).hexdigest() for texto in trechos])


def ler_vetores(trechos):
    with np.load(DADOS / "vetores-temas-qwen3.npz", allow_pickle=False) as arquivo:
        if not (np.array_equal(arquivo["id"], trechos.index.to_numpy())
                and np.array_equal(arquivo["sha256"], hash_trechos(trechos["trecho"]))):
            raise ValueError("A cópia dos vetores corresponde a outra versão dos trechos.")
        return arquivo["vetores"]


def comparar_representacoes(dados, embeddings):
    vetor = CountVectorizer(min_df=2)
    contagens = vetor.fit_transform(dados["trecho"])
    modelo = LatentDirichletAllocation(n_components=3, random_state=42, learning_method="batch",
                                       max_iter=80, doc_topic_prior=.1, topic_word_prior=.1)
    proporcoes = modelo.fit_transform(contagens)
    dominante = proporcoes.argmax(axis=1)
    embeddings = normalize(embeddings)
    grupo = KMeans(n_clusters=3, n_init=20, random_state=42).fit_predict(embeddings)
    cruzamento = pd.crosstab(dominante, grupo)
    i, j = linear_sum_assignment(-cruzamento.to_numpy())
    mapa = dict(zip(cruzamento.columns[j], cruzamento.index[i]))
    alinhado = np.array([mapa[g] for g in grupo])
    casos = dados.assign(lda=dominante, grupo=alinhado, peso_lda=proporcoes.max(axis=1))
    palavras = vetor.get_feature_names_out()
    resumos = []
    for g in range(3):
        termos = ", ".join(palavras[np.argsort(modelo.components_[g])[::-1][:4]])
        frequencia = np.asarray(contagens[alinhado == g].sum(axis=0)).ravel()
        frequentes = ", ".join(palavras[np.argsort(frequencia)[::-1][:4]])
        resumos.append((g, int((dominante == g).sum()), termos, int((alinhado == g).sum()), frequentes))
    perfis = pd.DataFrame(resumos, columns=["rótulo", "n LDA", "termos LDA", "n vetores", "termos do grupo"])
    return casos, perfis, adjusted_rand_score(dominante, alinhado)


def projetar_vetores(dados, embeddings, k=3):
    unicos = ~dados["trecho"].duplicated()
    vetores = normalize(embeddings[unicos])
    if not 1 <= k < len(vetores):
        raise ValueError("Escolha um número de vizinhos menor que o total de textos distintos.")
    pca = PCA(n_components=2, svd_solver="full")
    coord = pca.fit_transform(vetores)
    proximos = []
    for espaco in (vetores, coord):
        d = pairwise_distances(espaco)
        np.fill_diagonal(d, np.inf)
        proximos.append(np.argsort(d, axis=1, kind="stable")[:, :k])
    proporcao = np.mean([len(set(a) & set(b)) / k for a, b in zip(*proximos, strict=True)])
    projecao = dados.loc[unicos, ["grupo"]].assign(PC1=coord[:,0], PC2=coord[:,1])
    ids = projecao.index.to_numpy()
    vizinhancas = pd.DataFrame({"original": [", ".join(ids[x]) for x in proximos[0]],
                               "projeção": [", ".join(ids[x]) for x in proximos[1]]}, index=ids)
    return projecao, pca.explained_variance_ratio_, proporcao, vizinhancas


def figura_pca(projecao, proporcoes):
    figura, ax = plt.subplots(figsize=(7.2, 4.6), layout="constrained")
    cores = ("#2a6078", "#8d4a35", "#526746")
    for (grupo, dados), cor, marcador in zip(projecao.groupby("grupo"), cores, ("o", "s", "^"), strict=True):
        ax.scatter(dados["PC1"], dados["PC2"], color=cor, marker=marcador, label=f"Grupo {grupo}")
    pc1, pc2 = (f"{p:.1%}".replace(".", ",") for p in proporcoes)
    ax.set(xlabel=f"Componente 1 ({pc1})", ylabel=f"Componente 2 ({pc2})")
    ax.legend(title="Agrupamento no espaço original", loc="upper center")
    ax.grid(alpha=.18)
    return figura
