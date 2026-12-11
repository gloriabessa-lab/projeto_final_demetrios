# int4_arquivos.py
# Persistência em CSV único (;) com estrutura aninhada de franquias e filmes

import csv
import os

ARQUIVO_CSV_PADRAO = "cineordem.csv"

CABECALHO_CSV = [
    "franquia_id", "franquia_nome", "filme_id", "titulo",
    "ano", "ordem_cronologica", "ordem_lancamento", "assistido"
]


def salvar_dados_csv(franquias, caminho_arquivo=ARQUIVO_CSV_PADRAO):
    try:
        with open(caminho_arquivo, "w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo, delimiter=";")
            escritor.writerow(CABECALHO_CSV)

            for franq in franquias:
                if not franq["filmes"]:
                    escritor.writerow([franq["id"], franq["nome"], "", "", "", "", "", ""])
                else:
                    for filme in franq["filmes"]:
                        escritor.writerow([
                            franq["id"], franq["nome"], filme["id"],
                            filme["titulo"], filme["ano"],
                            filme["ordem_cronologica"], filme["ordem_lancamento"],
                            str(bool(filme.get("assistido", False)))
                        ])

        return True

    except OSError as erro:
        print(f"Erro ao salvar arquivo CSV: {erro}")
        return False


def carregar_dados_csv(caminho_arquivo=ARQUIVO_CSV_PADRAO):
    franquias = []

    if not os.path.exists(caminho_arquivo):
        return franquias

    try:
        with open(caminho_arquivo, "r", newline="", encoding="utf-8") as arquivo:
            linhas = list(csv.reader(arquivo, delimiter=";"))

        mapa = {}

        for linha in linhas[1:] if linhas and linhas[0][0] == "franquia_id" else linhas:
            if len(linha) < 2:
                continue

            id_franquia = int(linha[0].strip())

            if id_franquia not in mapa:
                mapa[id_franquia] = {
                    "id": id_franquia,
                    "nome": linha[1].strip(),
                    "filmes": []
                }
                franquias.append(mapa[id_franquia])

            if len(linha) >= 8 and linha[2].strip():
                mapa[id_franquia]["filmes"].append({
                    "id": int(linha[2]),
                    "titulo": linha[3].strip(),
                    "ano": int(linha[4]),
                    "ordem_cronologica": int(linha[5]),
                    "ordem_lancamento": int(linha[6]),
                    "assistido": linha[7].strip().lower() in ("true", "1", "sim", "yes")
                })

    except (OSError, ValueError, IndexError) as erro:
        print(f"Aviso ao ler '{caminho_arquivo}': {erro}")

    return franquias
