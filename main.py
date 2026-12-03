import Produtos
import Clientes


while True:

    print("=" * 40)
    print("       SISTEMA DE GERENCIAMENTO")
    print("                NEO LOJA")
    print("=" * 40)

    print("\nMENU PRINCIPAL")
    print("1 - Gerenciar produtos")
    print("2 - Gerenciar clientes")
    print("0 - Sair do sistema")

    print("=" * 40)

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        while True:

            print("\n--- GERENCIAMENTO DE PRODUTOS ---")
            print("1 - Cadastrar produto")
            print("2 - Consultar produtos")
            print("3 - Alterar produto")
            print("4 - Excluir produto")
            print("0 - Voltar ao menu principal")

            escolha = input("Escolha uma opção: ")

            if escolha == "1":
                Produtos.cadastrar_produto()

            elif escolha == "2":
                Produtos.consultar_produtos()

            elif escolha == "3":
                Produtos.alterar_produto()

            elif escolha == "4":
                Produtos.excluir_produto()

            elif escolha == "0":
                break

            else:
                print("Opção inválida!")


    elif opcao == "2":

        while True:

            print("\n--- GERENCIAMENTO DE CLIENTES ---")
            print("1 - Cadastrar cliente")
            print("2 - Consultar clientes")
            print("3 - Alterar cliente")
            print("4 - Excluir cliente")
            print("0 - Voltar ao menu principal")

            escolha = input("Escolha uma opção: ")

            if escolha == "1":
                Clientes.cadastrar_cliente()

            elif escolha == "2":
                Clientes.consultar_clientes()

            elif escolha == "3":
                Clientes.alterar_cliente()

            elif escolha == "4":
                Clientes.excluir_cliente()

            elif escolha == "0":
                break

            else:
                print("Opção inválida!")


    elif opcao == "0":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Tente novamente.")
