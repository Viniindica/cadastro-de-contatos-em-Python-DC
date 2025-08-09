def menu():
    while True:
        print("\CONSOLE:")
        print("1 - Cadastrar novo contato")
        print("2 - Listar contatos")
        print("3 - Editar contatos")
        print("4 - excluir contatos")
        print("5 - Sair")
        
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            print("Você escolheu: Cadastrar novo contato")  
            cadastrar_contatos()
        elif opcao == "2":
            print("Você escolheu: Listar contatos")
            listar_contatos()
        elif opcao == "3":
            print("Você escolheu: Editar contatos")
            editar_contatos()
        elif opcao == "4":
            print("Você escolheu: Excluir contatos")
            excluir_contatos()
        
        elif opcao == "5":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida! Tente novamente.")
contatos = {}
def cadastrar_contatos():
    id_contato = len(contatos) + 1  # coisa pra burro só conta quantos tem e soma 1
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")

    contatos[id_contato] = {
        "nome": nome,
        "telefone": telefone,
        "email": email
    }
def listar_contatos():
    for id_contato, dados in contatos.items():
        print(f"ID: {id_contato} | Nome: {dados['nome']} | Telefone: {dados['telefone']} | Email: {dados['email']}")
    print()

def editar_contatos():
    id_contato = int(input("Digite o ID do contato que deseja atualizar: "))
    if id_contato in contatos:
        nome = input("Novo nome (deixe vazio para manter o atual): ")
        telefone = input("Novo telefone (deixe vazio para manter o atual): ")
        email = input("Novo email (deixe vazio para manter o atual): ")

        if nome:
            contatos[id_contato]['nome'] = nome
        if telefone:
            contatos[id_contato]['telefone'] = telefone
        if email:
            contatos[id_contato]['email'] = email
        print("Contato atualizado com sucesso!\n")
    else:
        print("ID inválido.\n")

def excluir_contatos():
    id_contato = int(input("Digite o ID do contato que deseja excluir: "))
    if id_contato in contatos:
        del contatos[id_contato]
        print("Contato excluído com sucesso!\n")
    else:
        print("ID inválido.\n")

menu()