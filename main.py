from auth import cadastrar_usuario, login
from auth import login
from relatorios import total_alunos, alunos_por_curso
from alunos import (
    cadastrar_aluno,
    listar_alunos,
    atualizar_aluno,
    remover_aluno
)


print("1 - Cadastrar usuário")
print("2 - Login")

opcao = input("Escolha: ")

if opcao == "1":
    cadastrar_usuario()
elif opcao == "2":
    login()
else:
    print("Opção inválida")


if login():
    while True:
        print("\n📚 MENU - GESTÃO DE ALUNOS")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Atualizar aluno")
        print("4 - Remover aluno")
        print("5 - Relatórios")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            atualizar_aluno()
        elif opcao == "4":
            remover_aluno()
        elif opcao == '5':
            total_alunos()
            alunos_por_curso()    
        elif opcao == "0":
            print("👋 Saindo...")
            break
        else:
            print("❌ Opção inválida")