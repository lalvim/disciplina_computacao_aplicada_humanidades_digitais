"""Posiciona a leitura guiada nos notebooks gerados pelas unidades."""

from textwrap import fill


def celula_leitura(identificador: str, titulo: str, paragrafos: tuple[str, ...]) -> dict:
    blocos = [f"## {titulo}"]
    for texto in paragrafos:
        for paragrafo in texto.split("\n\n"):
            blocos.append(fill(" ".join(paragrafo.split()), width=86,
                               break_long_words=False, break_on_hyphens=False))
    return {
        "cell_type": "markdown",
        "id": identificador,
        "metadata": {},
        "source": "\n\n".join(blocos).splitlines(keepends=True),
    }


def inserir_leitura(
    celulas: list[dict],
    titulo: str,
    abertura: str,
    interpretacao: str = "",
    depois_de: str = "",
) -> None:
    """Insere um caso de abertura e, quando há experimento, lê sua saída."""
    analiticas = [
        (i, fonte)
        for i, celula in enumerate(celulas)
        if celula["cell_type"] == "code"
        if not (fonte := "".join(celula["source"])).startswith("# @title Preparação do ambiente")
    ]
    paragrafos = (abertura,)
    if interpretacao and analiticas:
        candidatas = [i for i, fonte in analiticas if depois_de in fonte]
        if not candidatas:
            raise ValueError(f"Célula de leitura não encontrada em {titulo}: {depois_de}")
        celulas.insert(candidatas[-1] + 1, celula_leitura(
            "leitura-saida", "Como interpretar o resultado", (interpretacao,),
        ))
    elif interpretacao:
        paragrafos += (interpretacao,)

    tem_preparacao = (
        len(celulas) > 1 and celulas[1]["cell_type"] == "code"
        and "".join(celulas[1]["source"]).startswith("# @title Preparação do ambiente")
    )
    celulas.insert(2 if tem_preparacao else 1, celula_leitura(
        "leitura-orientada", titulo, paragrafos,
    ))
