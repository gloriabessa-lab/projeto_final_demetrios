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

    #criação nova franquia
    nova_franquia = {
        "id" : id,
        "nome": nome_franquia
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
            return f"Franquia {nome_franquia} encontrada com sucesso!"
        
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
            
    
             



