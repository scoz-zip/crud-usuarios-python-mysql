from usuarios import listar, cadastrar, atualizar, excluir

 
while True:

    print("\n===== SISTEMA DE USUÁRIOS =====")
    print("1 - Cadastrar usuário")
    print("2 - Listar usuários")
    print("3 - Atualizar usuário")
    print("4 - Excluir usuário")
    print("5 - Sair")

    opcao = input("\n Escolha uma opção: ")

    if opcao == "1":

        cadastrar()

    elif opcao == "2":

        listar()

    elif opcao == "3":

        atualizar()

    elif opcao == "4":

        excluir()

    elif opcao == "5":

        print("Encerrando sistema...")
        break

    else:
        
        print("Opção inválida. Tente novamente.")