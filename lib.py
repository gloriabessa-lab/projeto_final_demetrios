
import csv
import os

ARQUIVO_CSV_PADRAO = "cineordem.csv"

# INTEGRANTE 1 - Gerência de Filmes
# Localizar franquia, gerar próximo ID, montar dicionário do filme (com assistido=False) e salvar
def cadastrar_filme(franquias, id_franquia, titulo, ano, ordem_cronologica, ordem_lancamento):
    for franq in franquias:
        if franq["id"] == id_franquia:
            if len(franq["filmes"]) == 0:
                novo_id = 1
            else:
                novo_id = franq["filmes"][-1]["id"] + 1

            novo_filme = {
                "id": novo_id,
                "titulo": str(titulo),
                "ano": int(ano),
                "ordem_cronologica": int(ordem_cronologica),
                "ordem_lancamento": int(ordem_lancamento),
                "assistido": False,
            }
            franq["filmes"].append(novo_filme)
            return f"Filme '{novo_filme['titulo']}' cadastrado com sucesso na franquia '{franq['nome']}'!"
    return f"Erro: Franquia com id {id_franquia} não encontrada."

# Percorrer franquias e filmes e montar texto formatado para exibição
def listar_filmes(franquias):
    if len(franquias) == 0:
        return "Nenhuma franquia cadastrada."

    linha = []
    for franq in franquias:
        linha.append(f"==== franquia: {franq['nome']} (id: {franq['id']}) ====")
        if len(franq["filmes"]) == 0:
            linha.append("Nenhum filme cadastrado nesta franquia.")
        else:
            for filme in franq["filmes"]:
                linha.append(
                    f"[{filme['id']}] {filme['titulo']} ({filme['ano']}) | "
                    f"cronologica: {filme['ordem_cronologica']} | "
                    f"lançamento: {filme['ordem_lancamento']} |"
                )
        linha.append("-" * 40)

    return "\n".join(linha)

# Buscar filmes pelo título (ignorando maiúsculas/minúsculas) em todas as franquias
def buscar_filme(franquias,termo):
    termo = str(termo).lower()
    achados = []

    for franq in franquias:
        for filme in franq["filmes"]:
            if termo in filme["titulo"].lower():
                achados.append(
                    f"[{filme['id']}] {filme['titulo']} ({filme['ano']}) - franquia: {franq['nome']}"
                )

    if len(achados) == 0:
        return f"Nenhum filme encontrado com '{termo}'."
    return "\n".join(achados)

# Localizar franquia e filme pelos IDs e atualizar os dados do filme
def alterar_filme(franquias, id_franquia, id_filme, titulo, ano, ordem_cronologica, ordem_lancamento):
    for franq in franquias:
        if franq["id"] == id_franquia:
            for filme in franq["filmes"]:
                if filme["id"] == id_filme:
                    filme["titulo"] = str(titulo)
                    filme["ano"] = int(ano)
                    filme["ordem_cronologica"] = int(ordem_cronologica)
                    filme["ordem_lancamento"] = int(ordem_lancamento)
                    return f"Filme '{filme['titulo']}' atualizado com sucesso!"
            return "filme não encontrado nessa franquia."
    return "franquia não encontrada."

# Localizar franquia e filme pelos IDs e remover o filme da lista
def excluir_filme(franquias, id_franquia, id_filme):
    for franq in franquias:
        if franq["id"] == id_franquia:
            for filme in franq["filmes"]:
                if filme["id"] == id_filme:
                    titulo_removido = filme["titulo"]
                    franq["filmes"].remove(filme)
                    return f"Filme '{titulo_removido}' excluído com sucesso!"
            return "filme não encontrado nessa franquia."
    return "franquia não encontrada."

# INTEGRANTE 2 - Franquias e Cronologia

def cadastrar_franquia(franquia, nome_franquia):
    nome_franquia = nome_franquia.strip()

    if not nome_franquia:
        return "Erro: Nome vazio!"

    for franq in franquia:
        if nome_franquia.lower() == franq["nome"].lower():
            return "Erro: Essa franquia já está cadastrada!"

    novo_id = franquia[-1]["id"] + 1 if franquia else 1

    franquia.append({
        "id": novo_id,
        "nome": nome_franquia,
        "filmes": []
    })

    return f"Franquia cadastrada com sucesso!\n{nome_franquia} cadastrada com id: {novo_id}."


def listar_franquias(franquia):
    if not franquia:
        return "Erro: Nenhuma franquia cadastrada!"

    linhas = []
    for franq in franquia:
        linhas.append(f"Franquia: {franq['nome']}\nid: {franq['id']}")

    return "\n".join(linhas) + "\n"


def buscar_franquia(franquia, nome_franquia):
    nome_franquia = nome_franquia.strip()

    for franq in franquia:
        if nome_franquia.lower() == franq["nome"].lower():
            return f"Franquia '{franq['nome']}' (id: {franq['id']}) encontrada com sucesso!"

    return f"Franquia '{nome_franquia}' não encontrada!"


def alterar_franquia(franquia, id_franquia, novo_nome):
    novo_nome = novo_nome.strip()

    if not novo_nome:
        return "Erro: Novo nome vazio!"

    for franq in franquia:
        if franq["id"] != id_franquia and franq["nome"].lower() == novo_nome.lower():
            return "Erro: O nome já está cadastrado em outra franquia!"

    for franq in franquia:
        if franq["id"] == id_franquia:
            franq["nome"] = novo_nome
            return "Nome da franquia alterado com sucesso!"

    return "Erro: Franquia não encontrada!"


def excluir_franquia(franquia, id_franquia):
    for franq in franquia:
        if franq["id"] == id_franquia:
            if franq["filmes"]:
                return "Erro: Não é possível excluir! A franquia possui filmes cadastrados!"

            franquia.remove(franq)
            return "Franquia removida com sucesso!"

    return "Erro: Franquia não encontrada!"


def listar_filmes_franquia(franquia, id_franquia):
    for franq in franquia:
        if franq["id"] == id_franquia:
            if not franq["filmes"]:
                return "Erro: A franquia não possui filmes cadastrados!"

            linhas = []
            for filme in franq["filmes"]:
                status = "Assistido" if filme.get("assistido", False) else "Não assistido"
                linhas.append(f"[{filme['id']}] {filme['titulo']} ({filme['ano']}) - {status}")

            return "\n".join(linhas) + "\n"

    return "Erro: Franquia não encontrada!"


def listar_filmes_anteriores(franquia, id_franquia, filme_escolhido):
    filme_escolhido = filme_escolhido.strip()

    for franq in franquia:
        if franq["id"] == id_franquia:
            alvo = None

            for filme in franq["filmes"]:
                if filme["titulo"].lower() == filme_escolhido.lower():
                    alvo = filme
                    break

            if alvo is None:
                return "Erro: Filme não cadastrado!"

            anteriores = [
                filme for filme in franq["filmes"]
                if filme["ordem_cronologica"] < alvo["ordem_cronologica"]
            ]

            anteriores.sort(key=lambda f: f["ordem_cronologica"])

            if not anteriores:
                return "Erro: Não existem filmes anteriores a esse!"

            return "\n".join(
                f"{f['titulo']}|{f['ordem_cronologica']}" for f in anteriores
            ) + "\n"

    return "Erro: Franquia não encontrada!"


def listar_ordem_cronologica(franquia, id_franquia):
    return listar_ordem(franquia, id_franquia, "ordem_cronologica")


def listar_ordem_de_lancamento(franquia, id_franquia):
    return listar_ordem(franquia, id_franquia, "ordem_lancamento")


def listar_ordem(franquia, id_franquia, campo):
    for franq in franquia:
        if franq["id"] == id_franquia:
            if not franq["filmes"]:
                return "Erro: A franquia não possui filmes cadastrados!"

            ordenados = sorted(franq["filmes"], key=lambda f: f[campo])

            return "\n".join(
                f"{f['titulo']}| {f[campo]}" for f in ordenados
            ) + "\n"

    return "Erro: Franquia não encontrada!"


# INTEGRANTE 1 - Gerência de Filmes

def cadastrar_filme(franquias, id_franquia, titulo, ano, ordem_cronologica, ordem_lancamento, assistido=False):
    titulo = str(titulo).strip()

    if not titulo:
        return "Erro: O título do filme não pode estar vazio."

    for franq in franquias:
        if franq["id"] == id_franquia:
            novo_id = max((f["id"] for f in franq["filmes"]), default=0) + 1

            franq["filmes"].append({
                "id": novo_id,
                "titulo": titulo,
                "ano": int(ano),
                "ordem_cronologica": int(ordem_cronologica),
                "ordem_lancamento": int(ordem_lancamento),
                "assistido": bool(assistido)
            })

            return f"Filme '{titulo}' cadastrado com sucesso na franquia '{franq['nome']}'!"

    return f"Erro: Franquia com id {id_franquia} não encontrada."


def listar_filmes(franquias):
    if not franquias:
        return "Nenhuma franquia cadastrada."

    linhas = []

    for franq in franquias:
        linhas.append(f"==== franquia: {franq['nome']} (id: {franq['id']}) ====")

        if not franq["filmes"]:
            linhas.append("Nenhum filme cadastrado nesta franquia.")

        for filme in franq["filmes"]:
            status = "Assistido" if filme.get("assistido", False) else "Não assistido"
            linhas.append(
                f"[{filme['id']}] {filme['titulo']} ({filme['ano']}) | "
                f"cronologica: {filme['ordem_cronologica']} | "
                f"lançamento: {filme['ordem_lancamento']} | status: {status}"
            )

        linhas.append("-" * 40)

    return "\n".join(linhas)


def buscar_filme(franquias, termo_busca):
    termo = str(termo_busca).strip()

    if not termo:
        return "Erro: Informe um título ou ID para buscar."

    resultados = []

    for franq in franquias:
        for filme in franq["filmes"]:
            if (termo.isdigit() and filme["id"] == int(termo)) or termo.lower() in filme["titulo"].lower():
                status = "Assistido" if filme.get("assistido", False) else "Não assistido"
                resultados.append(
                    f"Franquia: {franq['nome']} (id: {franq['id']}) | "
                    f"[{filme['id']}] {filme['titulo']} ({filme['ano']}) | "
                    f"Cron: {filme['ordem_cronologica']} | Lanç: {filme['ordem_lancamento']} | {status}"
                )

    return "\n".join(resultados) if resultados else f"Nenhum filme encontrado para '{termo}'."


def alterar_filme(franquias, id_franquia, id_filme, titulo=None, ano=None, ordem_cronologica=None, ordem_lancamento=None):
    for franq in franquias:
        if franq["id"] == id_franquia:
            for filme in franq["filmes"]:
                if filme["id"] == id_filme:
                    if titulo is not None and str(titulo).strip():
                        filme["titulo"] = str(titulo).strip()
                    if ano is not None:
                        filme["ano"] = int(ano)
                    if ordem_cronologica is not None:
                        filme["ordem_cronologica"] = int(ordem_cronologica)
                    if ordem_lancamento is not None:
                        filme["ordem_lancamento"] = int(ordem_lancamento)

                    return f"Filme '{filme['titulo']}' atualizado com sucesso!"

            return f"Erro: Filme com id {id_filme} não encontrado na franquia '{franq['nome']}'."

    return f"Erro: Franquia com id {id_franquia} não encontrada."


def excluir_filme(franquias, id_franquia, id_filme):
    for franq in franquias:
        if franq["id"] == id_franquia:
            for filme in franq["filmes"]:
                if filme["id"] == id_filme:
                    titulo = filme["titulo"]
                    franq["filmes"].remove(filme)
                    return f"Filme '{titulo}' removido com sucesso da franquia '{franq['nome']}'!"

            return f"Erro: Filme com id {id_filme} não encontrado na franquia '{franq['nome']}'."

    return f"Erro: Franquia com id {id_franquia} não encontrada."


# INTEGRANTE 3 - Lista e Progresso

def marcar_como_assistido(franquias, id_franquia, id_filme):
    return alterar_status(franquias, id_franquia, id_filme, True)


def desmarcar_como_assistido(franquias, id_franquia, id_filme):
    return alterar_status(franquias, id_franquia, id_filme, False)


def alterar_status(franquias, id_franquia, id_filme, status):
    for franq in franquias:
        if franq["id"] == id_franquia:
            for filme in franq["filmes"]:
                if filme["id"] == id_filme:
                    if filme.get("assistido", False) == status:
                        situacao = "assistido" if status else "não assistido"
                        return f"O filme '{filme['titulo']}' já está marcado como {situacao}!"

                    filme["assistido"] = status
                    acao = "marcado como assistido" if status else "desmarcado como assistido"
                    return f"Filme '{filme['titulo']}' {acao}!"

            return f"Erro: Filme com id {id_filme} não encontrado nessa franquia."

    return f"Erro: Franquia com id {id_franquia} não encontrada."


def gerar_lista_personalizada(franquias, id_franquia, filme_escolhido):
    for franq in franquias:
        if franq["id"] == id_franquia:
            alvo = next(
                (f for f in franq["filmes"] if f["titulo"].lower() == str(filme_escolhido).strip().lower()),
                None
            )

            if alvo is None:
                return "Erro: Filme não encontrado na franquia!"

            pendentes = [
                f"[{f['id']}] {f['titulo']} (Cron: {f['ordem_cronologica']})"
                for f in sorted(franq["filmes"], key=lambda f: f["ordem_cronologica"])
                if f["ordem_cronologica"] < alvo["ordem_cronologica"] and not f.get("assistido", False)
            ]

            if not pendentes:
                return f"Você já assistiu todos os filmes anteriores a '{alvo['titulo']}' em ordem cronológica!"

            return f"Filmes pendentes antes de '{alvo['titulo']}':\n" + "\n".join(pendentes)

    return f"Erro: Franquia com id {id_franquia} não encontrada."


def calcular_progresso(franquias, id_franquia):
    for franq in franquias:
        if franq["id"] == id_franquia:
            total = len(franq["filmes"])
            assistidos = sum(1 for f in franq["filmes"] if f.get("assistido", False))
            restantes = total - assistidos
            porcentagem = round(assistidos / total * 100, 2) if total else 0

            return (
                f"Progresso da franquia '{franq['nome']}':\n"
                f"- Assistidos: {assistidos}/{total}\n"
                f"- Restantes: {restantes}\n"
                f"- Percentual concluído: {porcentagem}%"
            )

    return f"Erro: Franquia com id {id_franquia} não encontrada."


# INTEGRANTE 4 - Persistência CSV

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
