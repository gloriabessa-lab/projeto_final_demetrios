# CINEORDEM
# Integrante 2 - Franquias e Cronologia
# Responsável por gerenciar franquias e consultar a ordem dos filmes .

def cadastrar_franquia(franquia, nome_franquia):
    nome_franquia = nome_franquia.strip() #tira espaços

    #verifica se o nome esta vazio
    if nome_franquia == "":
        return "Erro: Nome vazio!"
    
    #verifica se a franquia ja esta cadastrada
    for franq in franquia:
        if nome_franquia.lower() == franq["nome"].lower():
            return "Erro: Essa franquia já está cadastrada!"
        
    #verifica se a lista esta vazia ou nao para gerar o id
    if not franquia:
        id = 1
    else:
        id = franquia[-1]["id"] + 1

    filmes = []
    #criação nova franquia
    nova_franquia = {
        "id" : id,
        "nome": nome_franquia,
        "filmes": filmes
    }

    #adiciona esse novo dicionario ao final de franquias
    franquia.append(nova_franquia)

    return f"Franquia cadastrada com sucesso!\n{nome_franquia} cadastrada com id: {id}."

def listar_franquias(franquia):

    #verifica se nao ha nenhuma franquia cadastrada
    if not franquia:
        return "erro: Nenhuma franquia cadastrada!"

    #mostrar as franquias e seus ids
    lista_franquias = []
    for franq in franquia:
        linha = f"Franquia: {franq['nome']}\nid: {franq['id']}"
        lista_franquias.append(linha)

    lista_final = ""
    for linha in lista_franquias:
        lista_final = lista_final + linha + "\n"

    return lista_final

def buscar_franquia(franquia, nome_franquia):
    nome_franquia = nome_franquia.strip()

    #procura a franquia
    for franq in franquia:
        if nome_franquia.lower() == franq["nome"].lower():
            return f"Franquia encontrada com sucesso!\nDados:\nNome: {franq['nome']}\nId:{franq['id']}\nTotal de filmes: {len(franq['filmes'])}"
        
    return f"Franquia {nome_franquia} não encontrada!"

def alterar_franquia(franquia, id_franquia, novo_nome):
    novo_nome = novo_nome.strip()

    #testa se novo_nome está vazio
    if novo_nome == "":
        return "Erro: Novo nome vazio!"

    #procura se novo_nome já cadastrado em outra franquia
    for franq in franquia:
        if id_franquia != franq["id"]:
            if novo_nome.lower() == franq["nome"].lower():
                return "Erro: O nome já está cadastrado em outra franquia!"

    #altera o nome da franquia
    for franq in franquia:
        if id_franquia == franq["id"]:
            franq["nome"] = novo_nome
            return "Nome da franquia alterado com sucesso!"

    #caso nenhum dos testes anteriores nao funcionem retorna erro
    return "Erro: Franquia não encontrada!"

def excluir_franquia(franquia, id_franquia):

    for franq in franquia:
        if id_franquia == franq["id"]:

            if len(franq["filmes"]) > 0:
                return "Erro: Não é possível excluir! A franquia possui filmes cadastrados!"
            else:
                franquia.remove(franq)
                return "Franquia removida com sucesso!"
            
       
    return "Erro: Franquia não encontrada!"

def listar_filmes_franquia(franquia, id_franquia):

    for franq in franquia:
        if id_franquia == franq["id"]:
            if len(franq["filmes"]) != 0:

                lista_de_filmes = []
                for filmes in franq["filmes"]:
                    lista_de_filmes.append(filmes["titulo"])

                lista_de_filmes_exibida = ""
                for filmes in lista_de_filmes:
                    lista_de_filmes_exibida = lista_de_filmes_exibida + filmes + "\n"
                    
                return lista_de_filmes_exibida
            else: 
                return "Erro: A franquia não possui filmes cadastrados!"

    return "Erro: Franquia não encontrada!"

def listar_filmes_anteriores(franquia, id_franquia, filme_escolhido):
    filme_escolhido = filme_escolhido.strip()

    for franq in franquia:
        if id_franquia == franq["id"]:

            achei_filme = False
            for filme in franq["filmes"]:
                if filme_escolhido.lower() == filme["titulo"].lower():
                    filme_ordem_cronologica = filme["ordem_cronologica"]
                    achei_filme = True

            if achei_filme == False:
                return "Erro: Filme não cadastrado!" 


            filmes_anteriores = []
            for filme in franq["filmes"]:
                if filme["ordem_cronologica"] < filme_ordem_cronologica:
                    anteriores = filme
                    filmes_anteriores.append(anteriores)


            if len(filmes_anteriores) == 0:
                return "Erro: Não existe filmes anteriores a esse!"

            else:
                ordenados = []
                while len(filmes_anteriores) > 0:
                    menor_filme = filmes_anteriores[0]
                    for filme in filmes_anteriores:
                        if filme["ordem_cronologica"] < menor_filme["ordem_cronologica"]:
                            menor_filme = filme
                    ordenados.append(menor_filme)
                    filmes_anteriores.remove(menor_filme)
                            
                mostrar_filmes = ""
                for filme in ordenados:
                    mostrar_filmes = f"{mostrar_filmes} {filme['titulo']}| {filme['ordem_cronologica']}\n"
                                    
                return mostrar_filmes
               
    return "Erro: Franquia não encontrada!"

def listar_ordem_cronologica(franquia, id_franquia):

    for franq in franquia:
        if id_franquia == franq["id"]:

            if len(franq["filmes"]) != 0:
                copia_filmes = []
                for filme in franq["filmes"]:
                    copia_filmes.append(filme)

                ordenados = []
                while len(copia_filmes) > 0:
                    menor_filme = copia_filmes[0]
                    for filme in copia_filmes:
                        if filme["ordem_cronologica"] < menor_filme["ordem_cronologica"]:
                            menor_filme = filme
                    ordenados.append(menor_filme)
                    copia_filmes.remove(menor_filme)

                ordem_cronologica = ""
                for filme in ordenados:
                    ordem_cronologica = f"{ordem_cronologica} {filme['titulo']}| {filme['ordem_cronologica']}\n"

                return ordem_cronologica
            
            else:
                return "Erro: A franquia não possui filmes cadastrados!"

    return "Erro: Franquia não encontrada!"

def listar_ordem_de_lancamento(franquia, id_franquia):
    for franq in franquia:
        if id_franquia == franq["id"]:
    
            if len(franq["filmes"]) != 0:
    
                copia_filmes = []
                for filme in franq["filmes"]:
                    copia_filmes.append(filme)
    
                ordenados = []
    
                while len(copia_filmes) > 0:
                    menor_filme = copia_filmes[0]
                    for filme in copia_filmes:
                        if filme["ordem_lancamento"] < menor_filme["ordem_lancamento"]:
                            menor_filme = filme
                    ordenados.append(menor_filme)
                    copia_filmes.remove(menor_filme)
    
                ordem_de_lancamento= ""
                for filme in ordenados:
                    ordem_de_lancamento = f"{ordem_de_lancamento} {filme['titulo']}| {filme['ordem_lancamento']}\n"
    
                return ordem_de_lancamento
                
            else:
                return "Erro: A franquia não possui filmes cadastrados!"
    
    return "Erro: Franquia não encontrada!"




                  
                   

            
               




            
    
             



