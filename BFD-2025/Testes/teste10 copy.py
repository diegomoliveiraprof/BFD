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

    # Lista de empregados a serem inseridos
    empregados = [
        (1007, 'Inocêncio', 'Coitadinho da Silva', 'M', 5000.00, None, 4, 3),
        (1008, 'Luciana', 'Ferraz', 'F', 3800.00, 200.00, 3, 1),
        (1009, 'Eduardo', 'Pereira', 'M', 2500.00, None, 1, 4)
    ]
    # Executando os INSERTs com executemany para inserir várias de uma vez
    cursor.execute("""
        UPDATE empregados
        SET salario = 5500, comissao = 400 
        WHERE id_emp = %s
    """,('3',))


    conn.commit()
    print("Empregados apagados com sucesso!")

except Exception as e:
    print("Erro ao inserir empregados:", e)
    conn.rollback()

if cursor:
    cursor.close()
if conn:
    conn.close()
