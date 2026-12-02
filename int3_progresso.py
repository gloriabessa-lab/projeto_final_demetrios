# CINEORDEM
# Integrante 3 - Lista e Progresso
# Responsável pelo gerenciamento dos filmes assistidos.

filmes_assistidos = []


def marcar_como_assistido(filme):
    if filme not in filmes_assistidos:
        filmes_assistidos.append(filme)
        print("Filme marcado como assistido!")
    else:
        print("Esse filme já foi marcado como assistido!")


def desmarcar_como_assistido(filme):
    if filme in filmes_assistidos:
        filmes_assistidos.remove(filme)
        print("Filme desmarcado como assistido!")
    else:
        print("Esse filme não está marcado como assistido!")


def gerar_lista_personalizada(filmes, filme_escolhido):
    lista_personalizada = []

    for filme in filmes:
        if filme == filme_escolhido:
            break
        if filme not in filmes_assistidos:
            lista_personalizada.append(filme)

    return lista_personalizada
def calcular_progresso(filmes):
    total_filmes = len(filmes)
    quantidade_assistidos = 0

    for filme in filmes:
        if filme in filmes_assistidos:
            quantidade_assistidos += 1

    if total_filmes > 0:
        porcentagem = round((quantidade_assistidos/ total_filmes) * 100, 2)
    else:
        porcentagem = 0
    return quantidade_assistidos, total_filmes, porcentagem
# Testes
marcar_como_assistido("Barbie")
desmarcar_como_assistido("Barbie")
filmes = ["Barbie", "Titanic", "Avatar"]
marcar_como_assistido("Barbie")
marcar_como_assistido("Avatar")
print (calcular_progresso(filmes))
