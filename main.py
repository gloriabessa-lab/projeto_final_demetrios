# CINEORDEM - main.py
# Integrante 4 - Menu principal, validação de entradas e persistência automática

import lib


def ler_inteiro(mensagem):
    while True:
        entrada = input(mensagem).strip()
        try:
            return int(entrada)
        except ValueError:
            print("Erro: Digite um número inteiro válido.")


def ler_inteiro_opcional(mensagem, valor_atual):
    while True:
        entrada = input(f"{mensagem} [atual: {valor_atual}, Enter p/ manter]: ").strip()
        if entrada == "":
            return valor_atual
        try:
            return int(entrada)
        except ValueError:
            print("Erro: Digite um número inteiro válido ou pressione Enter.")


def encontrar_filme_em_franquia(franquias, id_franquia, id_filme):
    for franq in franquias:
        if franq["id"] == id_franquia:
            for filme in franq["filmes"]:
                if filme["id"] == id_filme:
                    return franq, filme
    return None, None


def exibir_menu():
    print("\n" + "=" * 45)
    print("              CINEORDEM - MENU")
    print("=" * 45)
    print("[1]  Cadastrar franquia")
    print("[2]  Listar franquias")
    print("[3]  Buscar franquia")
    print("[4]  Alterar franquia")
    print("[5]  Excluir franquia")
    print("[6]  Cadastrar filme")
    print("[7]  Listar todos os filmes")
    print("[8]  Buscar filme")
    print("[9]  Alterar filme")
    print("[10] Excluir filme")
    print("[11] Consultar filmes anteriores (cronologia)")
    print("[12] Consultar ordem cronológica da franquia")
    print("[13] Consultar ordem de lançamento da franquia")
    print("[14] Marcar filme como assistido")
    print("[15] Desmarcar filme como assistido")
    print("[16] Gerar lista personalizada (pendentes antes do alvo)")
    print("[17] Calcular progresso da franquia")
    print("[0]  Salvar e sair")
    print("=" * 45)


def main():
    franquias = lib.carregar_dados_csv(lib.ARQUIVO_CSV_PADRAO)
    print(f"Dados carregados ({len(franquias)} franquia(s) encontrada(s)).")

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            nome = input("Nome da nova franquia: ")
            resposta = lib.cadastrar_franquia(franquias, nome)
            print(resposta)
            if not resposta.startswith("Erro"):
                lib.salvar_dados_csv(franquias)

        elif opcao == "2":
            print(lib.listar_franquias(franquias))

        elif opcao == "3":
            nome = input("Nome da franquia para buscar: ")
            print(lib.buscar_franquia(franquias, nome))

        elif opcao == "4":
            id_franq = ler_inteiro("ID da franquia a alterar: ")
            novo_nome = input("Novo nome da franquia: ")
            resposta = lib.alterar_franquia(franquias, id_franq, novo_nome)
            print(resposta)
            if not resposta.startswith("Erro"):
                lib.salvar_dados_csv(franquias)

        elif opcao == "5":
            id_franq = ler_inteiro("ID da franquia a excluir: ")
            resposta = lib.excluir_franquia(franquias, id_franq)
            print(resposta)
            if not resposta.startswith("Erro"):
                lib.salvar_dados_csv(franquias)

        elif opcao == "6":
            if not franquias:
                print("Cadastre uma franquia antes de adicionar filmes.")
                continue
            id_franq = ler_inteiro("ID da franquia: ")
            titulo = input("Título do filme: ")
            ano = ler_inteiro("Ano de lançamento: ")
            ordem_cron = ler_inteiro("Posição na ordem cronológica: ")
            ordem_lanc = ler_inteiro("Posição na ordem de lançamento: ")
            resposta = lib.cadastrar_filme(franquias, id_franq, titulo, ano, ordem_cron, ordem_lanc)
            print(resposta)
            if not resposta.startswith("Erro"):
                lib.salvar_dados_csv(franquias)

        elif opcao == "7":
            print(lib.listar_filmes(franquias))

        elif opcao == "8":
            termo = input("Digite o título ou ID do filme: ")
            print(lib.buscar_filme(franquias, termo))

        elif opcao == "9":
            id_franq = ler_inteiro("ID da franquia: ")
            id_filme = ler_inteiro("ID do filme a alterar: ")
            _, filme_atual = encontrar_filme_em_franquia(franquias, id_franq, id_filme)
            if filme_atual is None:
                print("Erro: Franquia ou filme não encontrado.")
                continue

            novo_titulo = input(f"Novo título [atual: {filme_atual['titulo']}, Enter p/ manter]: ").strip()
            novo_ano = ler_inteiro_opcional("Novo ano", filme_atual["ano"])
            nova_cron = ler_inteiro_opcional("Nova ordem cronológica", filme_atual["ordem_cronologica"])
            nova_lanc = ler_inteiro_opcional("Nova ordem de lançamento", filme_atual["ordem_lancamento"])

            resposta = lib.alterar_filme(
                franquias,
                id_franq,
                id_filme,
                titulo=novo_titulo if novo_titulo != "" else None,
                ano=novo_ano,
                ordem_cronologica=nova_cron,
                ordem_lancamento=nova_lanc,
            )
            print(resposta)
            if not resposta.startswith("Erro"):
                lib.salvar_dados_csv(franquias)

        elif opcao == "10":
            id_franq = ler_inteiro("ID da franquia: ")
            id_filme = ler_inteiro("ID do filme a excluir: ")
            franq_encontrada, filme_encontrado = encontrar_filme_em_franquia(franquias, id_franq, id_filme)
            if filme_encontrado is None:
                print("Erro: Franquia ou filme não encontrado.")
                continue

            confirmacao = input(
                f"Confirma excluir '{filme_encontrado['titulo']}' da franquia '{franq_encontrada['nome']}'? (s/n): "
            ).strip().lower()
            if confirmacao in ("s", "sim"):
                resposta = lib.excluir_filme(franquias, id_franq, id_filme)
                print(resposta)
                if not resposta.startswith("Erro"):
                    lib.salvar_dados_csv(franquias)
            else:
                print("Exclusão cancelada.")

        elif opcao == "11":
            id_franq = ler_inteiro("ID da franquia: ")
            filme_escolhido = input("Título do filme de referência: ")
            print(lib.listar_filmes_anteriores(franquias, id_franq, filme_escolhido))

        elif opcao == "12":
            id_franq = ler_inteiro("ID da franquia: ")
            print(lib.listar_ordem_cronologica(franquias, id_franq))

        elif opcao == "13":
            id_franq = ler_inteiro("ID da franquia: ")
            print(lib.listar_ordem_de_lancamento(franquias, id_franq))

        elif opcao == "14":
            id_franq = ler_inteiro("ID da franquia: ")
            id_filme = ler_inteiro("ID do filme: ")
            resposta = lib.marcar_como_assistido(franquias, id_franq, id_filme)
            print(resposta)
            if not resposta.startswith("Erro"):
                lib.salvar_dados_csv(franquias)

        elif opcao == "15":
            id_franq = ler_inteiro("ID da franquia: ")
            id_filme = ler_inteiro("ID do filme: ")
            resposta = lib.desmarcar_como_assistido(franquias, id_franq, id_filme)
            print(resposta)
            if not resposta.startswith("Erro"):
                lib.salvar_dados_csv(franquias)

        elif opcao == "16":
            id_franq = ler_inteiro("ID da franquia: ")
            filme_escolhido = input("Título do filme alvo: ")
            print(lib.gerar_lista_personalizada(franquias, id_franq, filme_escolhido))

        elif opcao == "17":
            id_franq = ler_inteiro("ID da franquia: ")
            print(lib.calcular_progresso(franquias, id_franq))

        elif opcao == "0":
            lib.salvar_dados_csv(franquias)
            print("Dados salvos. Encerrando o CineOrdem...")
            break

        else:
            print("Opção inválida! Escolha um número do menu.")


if __name__ == "__main__":
    main()