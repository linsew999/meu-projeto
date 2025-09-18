import json
import os

# Caminho do arquivo JSON onde os dados dos livros serão salvos
ARQUIVO = "biblioteca.json"


def carregar_dados():
    """Carrega os dados do arquivo JSON. Se não existir, retorna uma lista vazia."""
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def salvar_dados(livros):
    """Salva a lista de livros no arquivo JSON."""
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(livros, f, indent=4, ensure_ascii=False)


def cadastrar_livro():
    """Cadastra um novo livro na biblioteca."""
    livros = carregar_dados()
    titulo = input("Título do livro: ")
    autor = input("Autor: ")
    ano = input("Ano de publicação: ")

    # Criando dicionário do livro
    livro = {
        "id": len(livros) + 1,
        "titulo": titulo,
        "autor": autor,
        "ano": ano
    }

    livros.append(livro)
    salvar_dados(livros)
    print(f"📚 Livro '{titulo}' cadastrado com sucesso!")


def listar_livros():
    """Lista todos os livros cadastrados."""
    livros = carregar_dados()
    if not livros:
        print("Nenhum livro cadastrado.")
        return

    print("\n--- Lista de Livros ---")
    for livro in livros:
        print(f"ID: {livro['id']} | {livro['titulo']} - {livro['autor']} ({livro['ano']})")
    print("------------------------\n")


def atualizar_livro():
    """Atualiza informações de um livro pelo ID."""
    livros = carregar_dados()
    listar_livros()
    if not livros:
        return

    try:
        id_livro = int(input("Digite o ID do livro que deseja atualizar: "))
    except ValueError:
        print("ID inválido!")
        return

    for livro in livros:
        if livro["id"] == id_livro:
            print(f"Editando livro: {livro['titulo']}")
            livro["titulo"] = input(f"Novo título ({livro['titulo']}): ") or livro["titulo"]
            livro["autor"] = input(f"Novo autor ({livro['autor']}): ") or livro["autor"]
            livro["ano"] = input(f"Novo ano ({livro['ano']}): ") or livro["ano"]

            salvar_dados(livros)
            print("✅ Livro atualizado com sucesso!")
            return

    print("Livro não encontrado.")


def excluir_livro():
    """Exclui um livro pelo ID."""
    livros = carregar_dados()
    listar_livros()
    if not livros:
        return

    try:
        id_livro = int(input("Digite o ID do livro que deseja excluir: "))
    except ValueError:
        print("ID inválido!")
        return

    for livro in livros:
        if livro["id"] == id_livro:
            livros.remove(livro)
            salvar_dados(livros)
            print(f"❌ Livro '{livro['titulo']}' removido com sucesso!")
            return

    print("Livro não encontrado.")


def menu():
    """Exibe o menu principal do sistema."""
    while True:
        print("\n==== Biblioteca ====")
        print("1. Cadastrar livro")
        print("2. Listar livros")
        print("3. Atualizar livro")
        print("4. Excluir livro")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_livro()
        elif opcao == "2":
            listar_livros()
        elif opcao == "3":
            atualizar_livro()
        elif opcao == "4":
            excluir_livro()
        elif opcao == "5":
            print("📕 Encerrando o sistema. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
