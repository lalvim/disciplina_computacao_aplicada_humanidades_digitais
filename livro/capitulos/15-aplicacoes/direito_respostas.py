"""Compara respostas extrativas e geradas com as mesmas passagens fictícias."""

from hashlib import sha256
import json
import re

from analises import DADOS, ler_csv, recuperar
from rag_local import ABSTENCAO, carregar_respostas

INSTRUCAO = (
    "Responda em português, com base somente nas passagens fornecidas. "
    "Distinga a alegação da parte do fundamento do juízo e a concessão da manutenção. "
    "Cite cada passagem usada com seu identificador entre colchetes, por exemplo [D01]. "
    "Se as passagens não sustentarem a resposta, escreva somente SEM EVIDÊNCIA."
)


def preparar_direito():
    documentos = ler_csv("direito")
    consultas = ler_csv("perguntas-direito")
    vocabulario = ler_csv("vocabulario-direito")
    busca = {id_q: (lexical, por_conceitos) for id_q, lexical, por_conceitos, _
             in recuperar(documentos, consultas, vocabulario)}
    perguntas = {q["id"]: q for q in consultas}
    textos = {doc["id"]: doc["trecho"] for doc in documentos}
    roteiro = json.loads((DADOS / "direito-roteiro-respostas.json").read_text(encoding="utf8"))
    ensaio = {}
    for item in roteiro:
        id_q = item["id"]
        if id_q in perguntas:
            consulta = perguntas[id_q]
            pergunta = consulta["pergunta"]
            evidencia = consulta["evidencia"]
            referencia = [evidencia] if evidencia else []
            ids = busca[id_q]
        else:
            pergunta = item["pergunta"]
            referencia = item["fontes_de_referencia"]
            ids = re.findall(r"\bD\d{2}\b", pergunta)
        contexto = {id_doc: textos[id_doc] for id_doc in ids if id_doc != "—"}
        trechos = "\n".join(f"[{id_doc}] {texto}" for id_doc, texto in contexto.items())
        mensagens = [{"role": "system", "content": INSTRUCAO},
                     {"role": "user", "content": f"Passagens:\n{trechos}\n\nPergunta: {pergunta}"}]
        ensaio[id_q] = {
            "pergunta": pergunta,
            "contexto": list(contexto),
            "mensagens": mensagens,
            "extrativa": extrair_resposta(contexto, item["padroes"]),
            "referencia": referencia,
        }
    return ensaio


def extrair_resposta(contexto, padroes):
    frases = [(id_doc, frase) for id_doc, texto in contexto.items()
              for frase in re.split(r"(?<=[.!?])\s+", texto)]
    selecionadas = []
    for padrao in padroes:
        marca = next((f"{frase} [{id_doc}]" for id_doc, frase in frases
                      if re.search(padrao, frase, flags=re.IGNORECASE)), None)
        if marca is None:
            return ABSTENCAO
        selecionadas.append(marca)
    return " ".join(dict.fromkeys(selecionadas))


def conferir_respostas(ensaio):
    geradas = carregar_respostas(ensaio, DADOS / "direito-respostas-geradas.json")
    rubrica = ler_csv("direito-rubrica-respostas")
    julgamentos = {(r["pergunta"], r["procedimento"]): r for r in rubrica}
    esperados = {(q, modo) for q in ensaio for modo in ("Extrativa", "Gerada")}
    if len(rubrica) != len(esperados) or julgamentos.keys() != esperados:
        raise ValueError("A rubrica precisa ter exatamente um julgamento por pergunta e procedimento.")
    linhas = []
    for q, item in ensaio.items():
        for modo, resposta in (("Extrativa", item["extrativa"]), ("Gerada", geradas[q]["resposta"])):
            julgamento = julgamentos[q, modo]
            if julgamento["sha256_resposta"] != sha256(resposta.encode("utf8")).hexdigest():
                raise ValueError("A rubrica se refere a outra resposta.")
            linhas.append({
                "pergunta": q,
                "procedimento": modo,
                "fontes": item["contexto"],
                "referencia": item["referencia"],
                "resposta": resposta,
                "conteudo": julgamento["conteudo"],
                "citacao": julgamento["citacao"],
                "abstencao": julgamento["abstencao"],
                "parecer": julgamento["parecer"],
            })
    return linhas
