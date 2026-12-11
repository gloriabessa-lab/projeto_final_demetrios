# CINEORDEM
# Integrante 1 - Gerência de filmes
# Responsável pelo gerenciamento dos filmes assistidos.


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

def excluir_filme(franquias, id_franquia, id_filme):
    for franq in franquias:
        if franq["id"] == id_franquia:
            for filme in franq["filmes"]:
                if filme["id"] == id_filme:
                    franq["filmes"].remove(filme)
                    return f"Filme '{filme['titulo']}' excluído com sucesso!"
            return "filme não encontrado nessa franquia."
    return "franquia não encontrada."