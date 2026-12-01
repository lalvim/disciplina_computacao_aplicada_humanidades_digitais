"""Compara dicionário e modelo spaCy em ocorrências anotadas por posição."""

from pathlib import Path
import re

import pandas as pd

DADOS = Path(__file__).resolve().parent / "dados"
TIPOS = {"PER": "PESSOA", "ORG": "ORGANIZACAO", "LOC": "LUGAR"}


def avaliar_ner():
    import spacy

    nlp = spacy.load("pt_core_news_sm", enable=["tok2vec", "ner"])
    documentos = pd.read_csv(DADOS / "documentos.csv").set_index("id_documento")
    autoridades = pd.read_csv(DADOS / "autoridades.csv", keep_default_na=False)
    referencia = pd.read_csv(DADOS / "ner-referencia-posicoes.csv")
    colunas = ["id_documento", "inicio", "fim", "tipo"]
    ouro = set(referencia[colunas].itertuples(index=False, name=None))

    formas = {}
    for entrada in autoridades.itertuples(index=False):
        for nome in [entrada.nome_canonico, *entrada.variantes.split(";")]:
            if nome.strip():
                formas[nome.strip()] = entrada.tipo
    alternativas = "|".join(re.escape(nome) for nome in sorted(formas, key=len, reverse=True))
    padrao = re.compile(rf"(?<!\w)(?:{alternativas})(?!\w)")
    regras = {(id_doc, m.start(), m.end(), formas[m.group()])
              for id_doc, texto in documentos["texto"].items() for m in padrao.finditer(texto)}
    preditos = {(id_doc, e.start_char, e.end_char, TIPOS[e.label_])
                for id_doc, doc in zip(documentos.index, nlp.pipe(documentos["texto"]))
                for e in doc.ents if e.label_ in TIPOS}

    resumo, erros = [], []
    for metodo, propostas in (("Dicionário", regras), ("spaCy", preditos)):
        acertos = len(propostas & ouro)
        resumo.append((metodo, acertos, len(propostas), len(ouro), acertos / len(propostas),
                       acertos / len(ouro), 2 * acertos / (len(propostas) + len(ouro))))
        for classe, conjunto in (("FP", propostas - ouro), ("FN", ouro - propostas)):
            for id_doc, inicio, fim, tipo in sorted(conjunto):
                trecho = documentos.at[id_doc, "texto"][inicio:fim]
                erros.append((metodo, classe, id_doc, inicio, fim, tipo, trecho))
    return (pd.DataFrame(resumo, columns=["método", "acertos", "propostas", "referência", "precisão", "revocação", "F1"]),
            pd.DataFrame(erros, columns=["método", "erro", *colunas, "trecho"]))
