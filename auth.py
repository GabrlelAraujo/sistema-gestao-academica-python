import sqlite3
from database import conectar

def cadastrar_usuario():
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        (usuario, senha)
    )

    conn.commit()
    conn.close()

    print("✅ Usuário cadastrado com sucesso!")


def login():
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
        (usuario, senha)
    )

    resultado = cursor.fetchone()
    conn.close()

    if resultado:
        print("✅ Login realizado com sucesso!")
        return True
    else:
        print("❌ Usuário ou senha incorretos.")
        return False
