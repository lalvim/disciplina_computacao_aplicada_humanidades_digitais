"""Reconstrói as transcrições a partir dos aparatos paralelos do poema."""

from pathlib import Path
import xml.etree.ElementTree as ET

NS = {"tei": "http://www.tei-c.org/ns/1.0"}
DADOS = Path(__file__).resolve().parent / "dados"
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"


def ler_tei(nome="letras-tei.xml"):
    arvore = ET.parse(DADOS / nome)
    testemunhos = [w.attrib[XML_ID] for w in arvore.findall(".//tei:listWit/tei:witness", NS)]
    versos, variantes = [], []
    for elemento in arvore.findall(".//tei:lg/tei:l", NS):
        numero = elemento.attrib["n"]
        partes = {sigla: [elemento.text or ""] for sigla in testemunhos}
        for aparato in elemento.findall("tei:app", NS):
            leituras = {w.removeprefix("#"): "".join(leitura.itertext())
                        for leitura in aparato for w in leitura.attrib["wit"].split()}
            if set(leituras) != set(testemunhos):
                raise ValueError(f"Falta uma leitura de testemunho no verso {numero}.")
            variantes.append((numero, leituras))
            for sigla in testemunhos:
                partes[sigla].extend([leituras[sigla], aparato.tail or ""])
        versos.append({"verso": numero, **{sigla: "".join(p) for sigla, p in partes.items()}})
    return versos, variantes
