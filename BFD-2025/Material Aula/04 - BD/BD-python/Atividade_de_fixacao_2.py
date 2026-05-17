import psycopg2

try:
    conn = psycopg2.connect(
        dbname="postgres",       
        user="postgres",       
        password="aluno",     
        host="localhost",        
        port="5432"              
    )

    cursor = conn.cursor()

    # Inserindo um novo cargo
    cursor.execute("""
        INSERT INTO cargos (nome_cargo)
        VALUES (%s)
    """, ('Analista de Dados',))

    # Inserindo um novo departamento
    cursor.execute("""
        INSERT INTO departamentos (nome_dept)
        VALUES (%s)
    """, ('Pesquisa e Desenvolvimento',))

    # Apagando um empregado pelo ID
    cursor.execute("""
        DELETE FROM empregados
        WHERE id_emp = %s
    """, (5,))  # substitua pelo ID que deseja apagar

        # Apagando um empregado pelo ID
    cursor.execute("""
        UPDATE empregados
        SET pr_nome = %s WHERE id_emp = %s
    """, ('João Marcos',1))  # substitua pelo ID que deseja apagar

    # Confirmando as alterações
    conn.commit()
    print("Operações realizadas com sucesso!")

except Exception as e:
    print("Erro ao executar operações:", e)
    conn.rollback()

if cursor:
    cursor.close()
if conn:
    conn.close()