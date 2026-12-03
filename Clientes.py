
clientes = []



def cadastrar_cliente():

    print("\n--- CADASTRO DE CLIENTE ---")

    codigo = input("Digite o código do cliente: ")

    for cliente in clientes:
        if cliente["codigo"] == codigo:
            print("Erro: já existe um cliente com esse código!")
            return

    nome = input("Digite o nome completo: ")

    if nome.strip() == "":
        print("Erro: o nome não pode ficar vazio!")
        return

    telefone = input("Digite o telefone: ")

    if telefone.strip() == "":
        print("Erro: o telefone não pode ficar vazio!")
        return

    email = input("Digite o e-mail: ")

    if "@" not in email or "." not in email:
        print("Erro: digite um e-mail válido!")
        return

    cliente = {
        "codigo": codigo,
        "nome": nome,
        "telefone": telefone,
        "email": email
    }

    clientes.append(cliente)

    print("\nCliente cadastrado com sucesso!")


def consultar_clientes():

    print("\n--- CLIENTES CADASTRADOS ---")

    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")

    else:
        for cliente in clientes:

            print("----------------------------")
            print("Código:", cliente["codigo"])
            print("Nome:", cliente["nome"])
            print("Telefone:", cliente["telefone"])
            print("E-mail:", cliente["email"])



def alterar_cliente():

    print("\n--- ALTERAR CLIENTE ---")

    codigo = input("Digite o código do cliente: ")

    encontrado = False

    for cliente in clientes:

        if cliente["codigo"] == codigo:

            print("Cliente encontrado!")

            novo_nome = input("Novo nome: ")

            if novo_nome.strip() == "":
                print("Erro: o nome não pode ficar vazio!")
                return

            novo_telefone = input("Novo telefone: ")

            if novo_telefone.strip() == "":
                print("Erro: o telefone não pode ficar vazio!")
                return

            novo_email = input("Novo e-mail: ")

            if "@" not in novo_email or "." not in novo_email:
                print("Erro: digite um e-mail válido!")
                return

            cliente["nome"] = novo_nome
            cliente["telefone"] = novo_telefone
            cliente["email"] = novo_email

            print("\nCliente alterado com sucesso!")

            encontrado = True
            break

    if encontrado == False:
        print("Cliente não encontrado.")



def excluir_cliente():

    print("\n--- EXCLUIR CLIENTE ---")

    codigo = input("Digite o código do cliente: ")

    encontrado = False

    for cliente in clientes:

        if cliente["codigo"] == codigo:

            clientes.remove(cliente)

            print("\nCliente excluído com sucesso!")

            encontrado = True
            break

    if encontrado == False:
        print("Cliente não encontrado.")
