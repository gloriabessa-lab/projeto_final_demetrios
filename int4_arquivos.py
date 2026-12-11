# int4_arquivos.py
# Persistência em CSV único (;) com estrutura aninhada de franquias e filmes

import csv
import os

ARQUIVO_CSV = "cineordem.csv"
CABECALHO = [
    "franquia_id",
    "franquia_nome",
    "filme_id",
    "titulo",
    "ano",
    "ordem_cronologica",
    "ordem_lancamento",
    "assistido",
]


def salvar_dados(franquias, caminho=ARQUIVO_CSV):
    try:
        with open(caminho, mode="w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f, delimiter=";")
            escritor.writerow(CABECALHO)

            for franq in franquias:
                if not franq["filmes"]:
                    escritor.writerow([franq["id"], franq["nome"], "", "", "", "", "", ""])
                else:
                    for filme in franq["filmes"]:
                        escritor.writerow([
                            franq["id"],
                            franq["nome"],
                            filme["id"],
                            filme["titulo"],
                            filme["ano"],
                            filme["ordem_cronologica"],
                            filme["ordem_lancamento"],
                            str(bool(filme.get("assistido", False))),
                        ])
        return True
    except OSError as erro:
        print(f"Erro ao gravar '{caminho}': {erro}")
        return False


def carregar_dados(caminho=ARQUIVO_CSV):
    franquias = []
    if not os.path.exists(caminho):
        return franquias

    mapa = {}
    try:
        with open(caminho, mode="r", newline="", encoding="utf-8") as f:
            linhas = list(csv.reader(f, delimiter=";"))

        if not linhas:
            return franquias

        inicio = 1 if linhas[0] and linhas[0][0] == "franquia_id" else 0

        for linha in linhas[inicio:]:
            if not linha or len(linha) < 2:
                continue

            franq_id = int(linha[0].strip())
            franq_nome = linha[1].strip()

            if franq_id not in mapa:
                nova_franq = {"id": franq_id, "nome": franq_nome, "filmes": []}
                mapa[franq_id] = nova_franq
                franquias.append(nova_franq)

            if len(linha) >= 8 and linha[2].strip() != "":
                mapa[franq_id]["filmes"].append({
                    "id": int(linha[2].strip()),
                    "titulo": linha[3].strip(),
                    "ano": int(linha[4].strip()),
                    "ordem_cronologica": int(linha[5].strip()),
                    "ordem_lancamento": int(linha[6].strip()),
                    "assistido": linha[7].strip().lower() in ("true", "1", "sim", "yes"),
                })
    except (OSError, ValueError) as erro:
        print(f"Aviso ao ler '{caminho}': {erro}")

    return franquias