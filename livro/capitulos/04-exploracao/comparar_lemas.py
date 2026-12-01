"""Aplica o lematizador e preserva o local de cada ocorrência."""

from pathlib import Path

import pandas as pd

DADOS = Path(__file__).resolve().parent / "dados"


def lematizar_excertos():
    import spacy

    fontes = pd.read_csv(DADOS / "trechos-lemas.csv")
    nlp = spacy.load("pt_core_news_sm", exclude=["ner"])
    linhas = []
    for id_doc, doc in zip(fontes["id"], nlp.pipe(fontes["texto"]), strict=True):
        for i, token in enumerate(doc):
            if token.is_alpha:
                inicio = max(0, i-4)
                trecho = doc[inicio:i+5].text
                linhas.append((id_doc, token.lower_, token.lemma_.casefold(), token.idx, trecho))
    return pd.DataFrame(linhas, columns=["id", "forma", "lema", "posição", "contexto"])
