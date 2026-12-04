"""Identifica os SVGs locais que receberam edição manual."""

from pathlib import Path

_MARCA_EDITORIAL = b"<!-- Diagrama revisado editorialmente. -->"


def diagrama_revisado(arquivo: Path) -> bool:
    """Preserva uma ilustração revisada ao reconstruir os materiais da unidade."""
    if not arquivo.is_file():
        return False
    with arquivo.open("rb") as svg:
        return svg.readline().rstrip() == _MARCA_EDITORIAL
