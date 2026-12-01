"""Incorpora os metadados da API e refaz a junção do catálogo em SQLite."""

from contextlib import closing
from pathlib import Path
import sqlite3

import pandas as pd

PASTA = Path(__file__).resolve().parent


def tabular_proposicoes(paginas):
    linhas = [
        (str(x["id"]), x["siglaTipo"], x["numero"], x["ano"], x["ementa"], x["uri"], i)
        for i, pagina in enumerate(paginas, 1) for x in pagina
    ]
    return pd.DataFrame(linhas, columns=["id", "tipo", "numero", "ano", "ementa", "uri", "pagina"])


def preparar_catalogo():
    brutos = PASTA / "dados" / "brutos"
    catalogo = pd.read_csv(brutos / "catalogo_messy.csv", sep=";", dtype="string")
    codigo = catalogo["codigo_municipio"].str.strip()
    fichas = catalogo[["id_documento"]].assign(
        codigo_municipio_chave=codigo.where(codigo.str.fullmatch(r"[0-9]{7}"))
    )
    municipios = pd.read_csv(brutos / "extrato_codigos_municipios_ibge.csv", dtype="string")
    if not municipios["codigo_municipio"].str.fullmatch(r"[0-9]{7}").fillna(False).all():
        raise ValueError("Há códigos inválidos na referência municipal.")
    return fichas, municipios


def juntar_sql(fichas, municipios, consulta):
    with closing(sqlite3.connect(":memory:")) as banco:
        fichas.to_sql("catalogo", banco, index=False)
        municipios.to_sql("municipios", banco, index=False)
        banco.execute("CREATE UNIQUE INDEX chave_municipal ON municipios(codigo_municipio)")
        return pd.read_sql_query(consulta, banco)


def conferir_juncao(fichas, municipios, consulta):
    sql = juntar_sql(fichas, municipios, consulta)
    pandas = fichas.merge(municipios, how="left", left_on="codigo_municipio_chave",
                         right_on="codigo_municipio", indicator=True, validate="many_to_one")
    pandas["vinculo"] = pandas.pop("_merge").map(
        {"both": "encontrada", "left_only": "sem referência"}
    )
    esperado = pandas[sql.columns].sort_values("id_documento").reset_index(drop=True)
    pd.testing.assert_frame_equal(sql.astype("string"), esperado.astype("string"))
    return sql
