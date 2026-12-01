"""Coleta duas páginas da Câmara e confere uma cópia arquivada."""

from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

DADOS = Path(__file__).resolve().parent / "dados"
MANIFESTO = "camara-pl-2024-manifesto.json"
CONSULTA = (
    "https://dadosabertos.camara.leg.br/api/v2/proposicoes"
    "?siglaTipo=PL&ano=2024&itens=3&pagina=1&ordem=ASC&ordenarPor=id"
)


def chave_consulta(url):
    partes = urlsplit(url)
    return partes.scheme, partes.netloc, partes.path, sorted(parse_qsl(partes.query))


def ler_paginas_camara(pasta=DADOS):
    pasta = Path(pasta)
    manifesto = json.loads((pasta / MANIFESTO).read_text(encoding="utf8"))
    consultas = manifesto["paginas"]
    proxima = consultas[0]["consulta"]
    ids, paginas = set(), []
    for pagina in consultas:
        if pagina["consulta"] != proxima:
            raise ValueError("A consulta da página não corresponde ao próximo endereço arquivado.")
        raw = (pasta / pagina["arquivo"]).read_bytes()
        if sha256(raw).hexdigest() != pagina["sha256"]:
            raise ValueError("O conteúdo arquivado mudou.")
        resposta = json.loads(raw)
        links = {link["rel"]: link["href"] for link in resposta["links"]}
        if chave_consulta(links["self"]) != chave_consulta(pagina["consulta"]):
            raise ValueError("A resposta veio de outra consulta.")
        registros = resposta["dados"]
        novos = {registro["id"] for registro in registros}
        if ids & novos or len(novos) != len(registros):
            raise ValueError("Há identificadores repetidos na coleta.")
        ids.update(novos)
        paginas.append(registros)
        proxima = links.get("next")
    if proxima != manifesto["proxima_pagina_nao_coletada"]:
        raise ValueError("O ponto em que a coleta parou diverge do manifesto.")
    return paginas, proxima



def capturar_paginas_camara(destino):
    """Obtém um novo recorte de até duas páginas em um diretório novo."""
    destino = Path(destino)
    if destino.exists():
        raise FileExistsError(destino)
    proxima = CONSULTA
    paginas, respostas = [], {}
    for numero in (1, 2):
        if proxima is None:
            break
        with urlopen(Request(proxima, headers={"Accept": "application/json"}), timeout=30) as fonte:
            raw = fonte.read()
            arquivo = f"camara-pl-2024-pagina-{numero}.json"
            respostas[arquivo] = raw
            paginas.append({"arquivo": arquivo, "consulta": proxima, "status_http": fonte.status,
                            "tipo": fonte.headers.get_content_type(), "sha256": sha256(raw).hexdigest()})
        links = {link["rel"]: link["href"] for link in json.loads(raw)["links"]}
        proxima = links.get("next")
    manifesto = {
        "fonte": "Câmara dos Deputados, Dados Abertos",
        "data_acesso": datetime.now(ZoneInfo("America/Sao_Paulo")).date().isoformat(),
        "recorte": "Até duas páginas de PLs de 2024, três itens por página, em ordem de identificador.",
        "paginas": paginas,
        "proxima_pagina_nao_coletada": proxima,
        "coleta_exaustiva": proxima is None,
    }
    destino.mkdir()
    for arquivo, conteudo in respostas.items():
        (destino / arquivo).write_bytes(conteudo)
    (destino / MANIFESTO).write_text(json.dumps(manifesto, ensure_ascii=False, indent=2) + "\n",
                                   encoding="utf8")
    return ler_paginas_camara(destino)
