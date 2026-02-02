from database import conectar

def cadastrar_aluno():
    nome = input("Nome do aluno: ")
    curso = input("Curso: ")
    idade = input("Idade: ")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO alunos (nome, curso, idade) VALUES (?, ?, ?)",
        (nome, curso, idade)
    )

    conn.commit()
    conn.close()

    print("✅ Aluno cadastrado com sucesso!")


def listar_alunos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alunos")
    alunos = cursor.fetchall()

    conn.close()

    print("\n📋 LISTA DE ALUNOS")
    for aluno in alunos:
        print(f"ID: {aluno[0]} | Nome: {aluno[1]} | Curso: {aluno[2]} | Idade: {aluno[3]}")


def atualizar_aluno():
    listar_alunos()
    aluno_id = input("\nID do aluno para atualizar: ")

    novo_nome = input("Novo nome: ")
    novo_curso = input("Novo curso: ")
    nova_idade = input("Nova idade: ")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE alunos
        SET nome = ?, curso = ?, idade = ?
        WHERE id = ?
        """,
        (novo_nome, novo_curso, nova_idade, aluno_id)
    )

    conn.commit()
    conn.close()

    print("✏️ Aluno atualizado com sucesso!")


def remover_aluno():
    listar_alunos()
    aluno_id = input("\nID do aluno para remover: ")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM alunos WHERE id = ?",
        (aluno_id,)
    )

    conn.commit()
    conn.close()

    print("🗑️ Aluno removido com sucesso!")