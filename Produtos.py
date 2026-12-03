
produtos = []



def cadastrar_produto():

    print("\n--- CADASTRO DE PRODUTO ---")

    codigo = input("Digite o código do produto: ")

    # Verifica se o código já existe
    for produto in produtos:
        if produto["codigo"] == codigo:
            print("Erro: já existe um produto com esse código!")
            return

    nome = input("Digite o nome do produto: ")

    if nome.strip() == "":
        print("Erro: o nome não pode ficar vazio!")
        return

    try:
        preco = float(input("Digite o preço do produto: "))
        estoque = int(input("Digite a quantidade em estoque: "))

    except ValueError:
        print("Erro: digite valores numéricos válidos!")
        return

    if preco < 0:
        print("Erro: o preço não pode ser negativo!")
        return

    if estoque < 0:
        print("Erro: o estoque não pode ser negativo!")
        return

    produto = {
        "codigo": codigo,
        "nome": nome,
        "preco": preco,
        "estoque": estoque
    }

    produtos.append(produto)

    print("\nProduto cadastrado com sucesso!")



def consultar_produtos():

    print("\n--- PRODUTOS CADASTRADOS ---")

    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")

    else:
        for produto in produtos:

            print("----------------------------")
            print("Código:", produto["codigo"])
            print("Nome:", produto["nome"])
            print("Preço: R$", produto["preco"])
            print("Estoque:", produto["estoque"])



def alterar_produto():

    print("\n--- ALTERAR PRODUTO ---")

    codigo = input("Digite o código do produto: ")

    encontrado = False

    for produto in produtos:

        if produto["codigo"] == codigo:

            print("Produto encontrado!")

            novo_nome = input("Novo nome: ")

            if novo_nome.strip() == "":
                print("Erro: o nome não pode ficar vazio!")
                return

            try:
                novo_preco = float(input("Novo preço: "))
                novo_estoque = int(input("Novo estoque: "))

            except ValueError:
                print("Erro: digite valores numéricos válidos!")
                return

            if novo_preco < 0:
                print("Erro: o preço não pode ser negativo!")
                return

            if novo_estoque < 0:
                print("Erro: o estoque não pode ser negativo!")
                return

            produto["nome"] = novo_nome
            produto["preco"] = novo_preco
            produto["estoque"] = novo_estoque

            print("\nProduto alterado com sucesso!")

            encontrado = True
            break

    if encontrado == False:
        print("Produto não encontrado.")



def excluir_produto():

    print("\n--- EXCLUIR PRODUTO ---")

    codigo = input("Digite o código do produto: ")

    encontrado = False

    for produto in produtos:

        if produto["codigo"] == codigo:

            produtos.remove(produto)

            print("\nProduto excluído com sucesso!")

            encontrado = True
            break

    if encontrado == False:
        print("Produto não encontrado.")
