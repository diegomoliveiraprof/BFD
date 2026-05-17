import psycopg2

try:
    # Conectando ao banco de dados
    conn = psycopg2.connect(
        dbname="postgres",       
        user="postgres",       
        password="aluno",     
        host="localhost",        
        port="5432"              
    )

    cursor = conn.cursor()

    # Executando os DELETEs
    cursor.execute("DELETE FROM empregados WHERE id_emp = %s", (8,))
    cursor.execute("DELETE FROM empregados WHERE id_emp = %s", (9,))

    conn.commit()
    print("Registros excluídos com sucesso!")

except Exception as e:
    print("Erro ao excluir registros:", e)
    conn.rollback()

if cursor:
    cursor.close()
if conn:
    conn.close()