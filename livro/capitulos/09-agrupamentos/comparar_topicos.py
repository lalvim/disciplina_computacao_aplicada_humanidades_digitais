"""Compara LDA e grupos de embeddings e avalia uma projeção dos vetores."""

from hashlib import sha256
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import cut_tree, dendrogram, linkage
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import KMeans
from sklearn.decomposition import LatentDirichletAllocation, PCA
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.manifold import TSNE
from sklearn.metrics import adjusted_rand_score, pairwise_distances, silhouette_samples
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


def ajustar_lda_comparacao(dados):
    vetor = CountVectorizer(min_df=2)
    contagens = vetor.fit_transform(dados["trecho"])
    modelo = LatentDirichletAllocation(n_components=3, random_state=42, learning_method="batch",
                                       max_iter=80, doc_topic_prior=.1, topic_word_prior=.1)
    proporcoes = modelo.fit_transform(contagens)
    return vetor.get_feature_names_out(), contagens, modelo, proporcoes


def comparar_representacoes(dados, embeddings):
    palavras, contagens, modelo, proporcoes = ajustar_lda_comparacao(dados)
    dominante = proporcoes.argmax(axis=1)
    embeddings = normalize(embeddings)
    grupo = KMeans(n_clusters=3, n_init=20, random_state=42).fit_predict(embeddings)
    cruzamento = pd.crosstab(dominante, grupo)
    i, j = linear_sum_assignment(-cruzamento.to_numpy())
    mapa = dict(zip(cruzamento.columns[j], cruzamento.index[i]))
    alinhado = np.array([mapa[g] for g in grupo])
    casos = dados.assign(lda=dominante, grupo=alinhado, peso_lda=proporcoes.max(axis=1))
    resumos = []
    for g in range(3):
        termos = ", ".join(palavras[np.argsort(modelo.components_[g])[::-1][:4]])
        frequencia = np.asarray(contagens[alinhado == g].sum(axis=0)).ravel()
        frequentes = ", ".join(palavras[np.argsort(frequencia)[::-1][:4]])
        resumos.append((g, int((dominante == g).sum()), termos, int((alinhado == g).sum()), frequentes))
    perfis = pd.DataFrame(resumos, columns=["rótulo", "n LDA", "termos LDA", "n vetores", "termos do grupo"])
    return casos, perfis, adjusted_rand_score(dominante, alinhado)


def agrupar_ward(embeddings, n_grupos=3):
    if not 2 <= n_grupos < len(embeddings):
        raise ValueError("Escolha um corte entre 2 grupos e o total de excertos menos um.")
    vetores = normalize(embeddings)
    arvore = linkage(vetores, method="ward")
    grupos = cut_tree(arvore, n_clusters=n_grupos).ravel()
    altura = (arvore[-n_grupos, 2] + arvore[1 - n_grupos, 2]) / 2
    return arvore, altura, grupos


def perfilar_grupos_textuais(dados, embeddings, grupos):
    palavras, contagens, _, proporcoes = ajustar_lda_comparacao(dados)
    rotulos = np.unique(grupos)
    totais = np.vstack([np.asarray(contagens[grupos == g].sum(axis=0)).ravel()
                        for g in rotulos])
    comprimento = totais.sum(axis=1, keepdims=True)
    pesos = (totais / comprimento) * np.log1p(comprimento.mean() / totais.sum(axis=0))

    vetores = normalize(embeddings)
    separacao = silhouette_samples(vetores, grupos, metric="euclidean")
    perfis = []
    casos = []
    for g, peso in zip(rotulos, pesos, strict=True):
        indices = np.flatnonzero(grupos == g)
        centro = vetores[indices].mean(axis=0)
        distancias = np.linalg.norm(vetores[indices] - centro, axis=1)
        tipico = indices[distancias.argmin()]
        fronteira = indices[separacao[indices].argmin()]
        termos = ", ".join(palavras[np.argsort(-peso, kind="stable")[:4]])
        perfis.append((g, len(indices), termos, *proporcoes[indices].mean(axis=0)))
        for tipo, i in (("Típico", tipico), ("Fronteira", fronteira)):
            casos.append((g, tipo, dados.index[i], float(separacao[i]), dados.iloc[i]["trecho"]))

    periodos = pd.crosstab(grupos, dados["periodo"].to_numpy()).rename_axis("Grupo")
    perfis = pd.DataFrame(perfis, columns=["Grupo", "N", "Termos c-TF-IDF",
                                         "Tópico 0", "Tópico 1", "Tópico 2"]).set_index("Grupo")
    casos = pd.DataFrame(casos, columns=["Grupo", "Papel", "Excerto", "Silhueta", "Trecho"])
    return perfis.join(periodos), casos


def figura_hierarquia_textual(arvore, altura):
    figura, ax = plt.subplots(figsize=(8.4, 4.4), layout="constrained")
    dendrogram(arvore, truncate_mode="lastp", p=12, ax=ax,
               color_threshold=altura, above_threshold_color="#4c4c4c")
    ax.axhline(altura, color="#303030", linestyle="--",
               label=f"Corte em {altura:.2f}".replace(".", ","))
    ax.set(xlabel="Ramos resumidos (número de excertos entre parênteses)",
           ylabel="Altura da fusão (Ward)")
    ax.legend(loc="upper right")
    return figura


def _indices_vizinhos(vetores, k):
    if not 1 <= k < len(vetores):
        raise ValueError("Escolha um número de vizinhos menor que o total de textos distintos.")
    distancias = pairwise_distances(vetores)
    np.fill_diagonal(distancias, np.inf)
    return np.argsort(distancias, axis=1, kind="stable")[:, :k]


def _conferir_vizinhanca(ids, original, projetada):
    k = original.shape[1]
    taxa = np.mean([len(set(a) & set(b)) / k for a, b in zip(original, projetada, strict=True)])
    vizinhos = pd.DataFrame({"original": [", ".join(ids[x]) for x in original],
                             "projeção": [", ".join(ids[x]) for x in projetada]}, index=ids)
    return taxa, vizinhos


def projetar_vetores(dados, embeddings, k=3):
    unicos = ~dados["trecho"].duplicated()
    vetores = normalize(embeddings[unicos])
    original = _indices_vizinhos(vetores, k)
    pca = PCA(n_components=2, svd_solver="full")
    coord = pca.fit_transform(vetores)
    projecao = dados.loc[unicos, ["grupo"]].assign(PC1=coord[:, 0], PC2=coord[:, 1])
    proporcao, vizinhancas = _conferir_vizinhanca(
        projecao.index.to_numpy(), original, _indices_vizinhos(coord, k)
    )
    return projecao, pca.explained_variance_ratio_, proporcao, vizinhancas


def projetar_tsne(dados, embeddings, perplexidades=(5, 10), k=3, semente=42):
    unicos = ~dados["trecho"].duplicated()
    vetores = normalize(embeddings[unicos])
    original = _indices_vizinhos(vetores, k)
    rotulos = dados.loc[unicos, ["grupo"]]
    projecoes, taxas, vizinhancas = {}, {}, {}
    for perplexidade in perplexidades:
        modelo = TSNE(n_components=2, perplexity=perplexidade, init="pca",
                      learning_rate="auto", method="exact", random_state=semente)
        coord = modelo.fit_transform(vetores)
        projecoes[perplexidade] = rotulos.assign(x=coord[:, 0], y=coord[:, 1])
        taxa, vizinhos = _conferir_vizinhanca(
            rotulos.index.to_numpy(), original, _indices_vizinhos(coord, k)
        )
        taxas[perplexidade] = taxa
        vizinhancas[perplexidade] = vizinhos
    return projecoes, taxas, vizinhancas


def figura_tsne(projecoes):
    figura, eixos = plt.subplots(1, len(projecoes), figsize=(8.8, 4.3),
                               squeeze=False, layout="constrained")
    for ax, (perplexidade, projecao) in zip(eixos[0], projecoes.items(), strict=True):
        _marcar_grupos(ax, projecao, "x", "y")
        ax.set(title=f"Perplexidade {perplexidade}", xticks=[], yticks=[], aspect="equal")
        ax.set_box_aspect(1)
        ax.margins(.16)
        if "T009" in projecao.index:
            x, y = projecao.loc["T009", ["x", "y"]]
            ax.annotate("T009", (x, y), xytext=(-5, 7), textcoords="offset points", ha="right")
    handles, rotulos = eixos[0, 0].get_legend_handles_labels()
    figura.legend(handles, rotulos, loc="outside lower center", ncol=3, frameon=False)
    return figura


def _marcar_grupos(ax, projecao, x, y):
    cores = ("#2a6078", "#8d4a35", "#526746")
    for (grupo, dados), cor, marcador in zip(projecao.groupby("grupo"), cores, ("o", "s", "^"), strict=True):
        ax.scatter(dados[x], dados[y], color=cor, marker=marcador, label=f"Grupo {grupo}")


def figura_pca(projecao, proporcoes):
    figura, ax = plt.subplots(figsize=(7.2, 4.6), layout="constrained")
    _marcar_grupos(ax, projecao, "PC1", "PC2")
    pc1, pc2 = (f"{p:.1%}".replace(".", ",") for p in proporcoes)
    ax.set(xlabel=f"Componente 1 ({pc1})", ylabel=f"Componente 2 ({pc2})")
    ax.legend(title="Agrupamento no espaço original", loc="upper center")
    ax.grid(alpha=.18)
    return figura
