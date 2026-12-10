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
                "ordem_lancamento": int(ordem_lancamento)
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
                    f"lançamento: {filme['ordem_lancamento']}"
                )
        linha.append("-" * 40)

    return "\n".join(linha)

#teste
if __name__ == "__main__":
    franquias_teste = [{"id": 1, "nome": "Matrix", "filmes": []}]
    print(cadastrar_filme(franquias_teste, 1, "Matrix", 1999, 1, 1))
    print(listar_filmes(franquias_teste))

