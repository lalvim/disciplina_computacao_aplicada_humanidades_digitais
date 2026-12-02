"""Busca local, linha de base extrativa e geração com um GGUF opcional."""

from hashlib import sha256
import json
from pathlib import Path
import re

import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DADOS = Path(__file__).resolve().parent / "dados"
ABSTENCAO = "SEM EVIDÊNCIA"
INSTRUCAO = (
    "Responda em português com base somente nos trechos. Preserve números, datas e negações. "
    "Cite cada trecho usado com o identificador entre colchetes, por exemplo [F001.1]. "
    "Se os trechos não sustentarem a resposta, escreva somente SEM EVIDÊNCIA."
)


def preparar_rag():
    corpus = pd.read_csv(DADOS / "corpus_local.csv")
    linhas = []
    for doc in corpus.itertuples(index=False):
        for posicao, trecho in enumerate(re.split(r"(?<=[.!?;])\s+", doc.texto), 1):
            linhas.append((f"{doc.id_documento}.{posicao}", doc.ano, doc.titulo, trecho))
    trechos = pd.DataFrame(linhas, columns=["id", "ano", "titulo", "trecho"]).set_index("id")
    texto = [f"{row.ano} {row.titulo}. {row.trecho}" for row in trechos.itertuples()]
    vetor = TfidfVectorizer(ngram_range=(1, 2), strip_accents="unicode")
    matriz = vetor.fit_transform(texto)
    svd = TruncatedSVD(n_components=8, random_state=42)
    densos = svd.fit_transform(matriz)
    perguntas = json.loads((DADOS / "rag-perguntas.json").read_text(encoding="utf8"))
    resultados = {}
    for q in perguntas:
        consulta = vetor.transform([q["pergunta"]])
        lexical = cosine_similarity(consulta, matriz)[0]
        densa = cosine_similarity(svd.transform(consulta), densos)[0]
        listas = []
        for similaridade in (lexical, densa):
            listas.append([id_trecho for id_trecho, score in
                           sorted(zip(trechos.index, similaridade), key=lambda par: (-par[1], par[0]))
                           if score > 1e-9])
        pontos = {}
        for ids in listas:
            for rank, id_trecho in enumerate(ids, 1):
                pontos[id_trecho] = pontos.get(id_trecho, 0) + 1 / (10 + rank)
        hibrida = sorted(pontos, key=lambda id_trecho: (-pontos[id_trecho], id_trecho))
        contexto = trechos.loc[hibrida[:4]]
        mensagens, extracao = preparar_respostas(q, contexto)
        resultados[q["id"]] = {
            "lexical": listas[0][:4], "densa": listas[1][:4], "hibrida": hibrida[:4],
            "mensagens": mensagens, "extrativa": extracao, "evidencia": q["evidencia"],
        }
    return resultados


def preparar_respostas(pergunta, contexto):
    linhas = [f"[{id_trecho}] ({d.ano}, {d.titulo}) {d.trecho}"
              for id_trecho, d in contexto.iterrows()]
    mensagem = f"Trechos:\n" + "\n".join(linhas) + f'\n\nPergunta: {pergunta["pergunta"]}'
    mensagens = [{"role": "system", "content": INSTRUCAO}, {"role": "user", "content": mensagem}]
    selecao = [
        f"{d.trecho} [{id_trecho}]"
        for id_trecho, d in contexto.iterrows()
        if (pergunta.get("ano") is None or d.ano == pergunta["ano"])
        and re.search(pergunta["padrao"], d.trecho, re.IGNORECASE)
    ]
    return mensagens, " ".join(selecao) or ABSTENCAO


def gerar(rag, caminho_modelo):
    from llama_cpp import Llama

    modelo = Llama(model_path=str(caminho_modelo), n_ctx=2048, n_threads=2,
                   seed=42, chat_format="chatml", verbose=False)
    respostas = {}
    for id_pergunta, row in rag.items():
        saida = modelo.create_chat_completion(row["mensagens"], temperature=0, max_tokens=96)
        resposta = saida["choices"][0]["message"]["content"].strip()
        respostas[id_pergunta] = {"hash_mensagens": hash_mensagens(row["mensagens"]),
                                  "resposta": resposta, "termino": saida["choices"][0]["finish_reason"]}
    return respostas


def hash_mensagens(mensagens):
    return sha256(json.dumps(mensagens, ensure_ascii=False, sort_keys=True).encode("utf8")).hexdigest()


def carregar_respostas(rag, arquivo=DADOS / "rag-geracao-gravada.json"):
    pacote = json.loads(Path(arquivo).read_text(encoding="utf8"))
    respostas = pacote["respostas"]
    if set(respostas) != set(rag) or any(
        r["hash_mensagens"] != hash_mensagens(rag[id_pergunta]["mensagens"])
        for id_pergunta, r in respostas.items()
    ):
        raise ValueError("O contexto ou a instrução mudou. Regenere as respostas do modelo.")
    return respostas


def resumir_rag(rag, geradas):
    rubrica = pd.read_csv(DADOS / "rag-rubrica.csv")
    esperados = {(q, m) for q in rag for m in ("Extrativa", "Gerada")}
    julgamentos = set(zip(rubrica["pergunta"], rubrica["metodo"]))
    if julgamentos != esperados or len(rubrica) != len(esperados):
        raise ValueError("A rubrica precisa ter um julgamento por pergunta e procedimento.")
    linhas = []
    for q, r in rag.items():
        for metodo, rotulo in (("lexical", "Lexical"), ("densa", "Densa"), ("hibrida", "Híbrida")):
            linhas.append((q, rotulo, len(set(r[metodo]) & set(r["evidencia"])), len(r["evidencia"])))
        for metodo, resposta in (("Extrativa", r["extrativa"]), ("Gerada", geradas[q]["resposta"])):
            julgamento = rubrica.loc[(rubrica["pergunta"] == q) & (rubrica["metodo"] == metodo)].iloc[0]
            if julgamento["hash_resposta"] != sha256(resposta.encode("utf8")).hexdigest():
                raise ValueError("A rubrica foi preenchida para outra resposta.")
    recuperacao = pd.DataFrame(linhas, columns=["pergunta", "busca", "trechos encontrados", "trechos de referência"])
    colunas = ["resposta_completa_e_sustentada", "citacoes_corretas", "abstencao_adequada"]
    return recuperacao.groupby("busca", sort=False).sum(numeric_only=True), rubrica.groupby("metodo")[colunas].agg(["sum", "count"])
