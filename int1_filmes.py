# CINEORDEM
# Integrante 1 - Gerência de filmes
# Responsável pelo gerenciamento dos filmes assistidos.

filmes = []

def cadastrar_filme():
    titulo = input("Digite o nome do filme: ")
    ano = input("Digite o ano de lançamento: ")
    franquia = input("Digite o nome da franquia: ")

    filme = {
        "titulo": titulo,
        "ano": ano,
        "franquia": franquia
    }

    filmes.append(filme)

    print("Filme cadastrado com sucesso!")


def listar_filmes():
    if len(filmes) == 0:
        print("Nenhum filme cadastrado!")
    else:
        print("\n===== LISTA DE FILMES =====")

        for i in filmes:
            print("Título:", i["titulo"])
            print("Ano:", i["ano"])
            print("Franquia:", i["franquia"])
            print("--------------------------")



cadastrar_filme()

listar_filmes()
