from database import conectar

def total_alunos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM alunos")
    total = cursor.fetchone()[0]

    conn.close()
    print(f"\n📊 Total de alunos cadastrados: {total}")


def alunos_por_curso():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT curso, COUNT(*)
        FROM alunos
        GROUP BY curso
    """)

    resultados = cursor.fetchall()
    conn.close()

    print("\n📊 Alunos por curso:")
    for curso, quantidade in resultados:
        print(f"- {curso}: {quantidade}")