contato = []

def adicionar(contatos):
    nome = input("Nome: ")
    telefone = int(input("Telefone: "))

    if nome == "" or telefone == "":
        print("Nome e telefone não podem ficar vazios.")
        return

    contatos.append({"nome": nome, "telefone": telefone})
    print("contato adicionado!")

def listar(contatos):
    if len(contatos) == 0:
        print("nenhum contato adicionado!")
        return

    for i, c in enumerate(contatos, start=1):
        print(f"{i} - c{['come']} - c{['telefone']}")

def buscar(contatos):
    termo = input("Buscar por nome: ").strip().lower()
    achou = False

    for c in contatos:
        if termo in c["nome"].lower():
            print(f"{c['nome']} - {c['telefone']}")
            achou = True

    if not achou:
        print("Nenhum contato encontrado.")

def remover(contatos):
    if len(contatos) == 0:
        print("nunhum contato para remover.")
        return

    listar(contatos)

    try:
        numero = int(input("Número do contato a remover: "))
    except ValueError:
        print("Digite um número válido.")
        return

    if 1 <= numero <= len(contatos):
        removido = contatos.pop(numero - 1)
        print(f"{removido['nome']} foi removido.")
    else:
        print("Esse número não existe na lista.")


def mostrar_menu():
    print("\n============agenda============")
    print("1 - adicionar contato")
    print("2 - listar contatos")
    print("3 - buscar contato")
    print("4 - remover contato")
    print("0 - sair")


contatos = []

while True:
    mostrar_menu()
    opcao = input("escolha: ")

    if opcao == "1":
        adicionar(contatos)
    elif opcao == "2":
        listar(contatos)
    elif opcao == "3":
        buscar(contatos)
    elif opcao == "4":
        remover(contatos)
    elif opcao == "0":
       print("até mais!")
       break
    else:
        print("Opção invalida.")