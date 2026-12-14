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


