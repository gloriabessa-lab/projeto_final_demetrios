
# CINEORDEM
# Integrante 3 - Lista e Progresso
# Responsável pelo gerenciamento dos filmes assistidos.


def marcar_como_assistido(franquias, id_franquia, id_filme):
    for franquia in franquias:
        if franquia["id"] == id_franquia:
            for filme in franquia["filmes"]:
                if filme["id"] == id_filme:
                    if not filme["assistido"]:
                        filme["assistido"] = True
                        return "Filme marcado como assistido!"
                    else:
                        return "Esse filme já foi marcado como assistido!"

            return "Filme não encontrado!"

    return "Franquia não encontrada!"


def desmarcar_como_assistido(franquias, id_franquia, id_filme):
    for franquia in franquias:
        if franquia["id"] == id_franquia:
            for filme in franquia["filmes"]:
                if filme["id"] == id_filme:
                    if filme["assistido"]:
                        filme["assistido"] = False
                        return "Filme desmarcado como assistido!"
                    else:
                        return "Esse filme não está marcado como assistido!"

            return "Filme não encontrado!"

    return "Franquia não encontrada!"


def gerar_lista_personalizada(franquias, id_franquia, id_filme):
    lista_personalizada = []

    for franquia in franquias:
        if franquia["id"] == id_franquia:
            ordem_escolhida = None

            for filme in franquia["filmes"]:
                if filme["id"] == id_filme:
                    ordem_escolhida = filme["ordem_cronologica"]
                    break

            if ordem_escolhida is None:
                return "Filme não encontrado!"

            for filme in franquia["filmes"]:
                if filme["ordem_cronologica"] < ordem_escolhida:
                    if not filme["assistido"]:
                        lista_personalizada.append(filme)

            lista_personalizada.sort(
                key=lambda filme: filme["ordem_cronologica"]
            )

            return lista_personalizada

    return "Franquia não encontrada!"


def calcular_progresso(franquias, id_franquia):
    for franquia in franquias:
        if franquia["id"] == id_franquia:
            total_filmes = len(franquia["filmes"])
            quantidade_assistidos = 0

            for filme in franquia["filmes"]:
                if filme["assistido"]:
                    quantidade_assistidos += 1

            if total_filmes > 0:
                porcentagem = round(
                    (quantidade_assistidos / total_filmes) * 100, 2
                )
            else:
                porcentagem = 0

            return quantidade_assistidos, total_filmes, porcentagem

    return "Franquia não encontrada!"
