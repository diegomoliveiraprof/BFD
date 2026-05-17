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

    cursor.execute("INSERT INTO cargos (nome_cargo) VALUES (%s)", ('Analista',))
    cursor.execute("insert into departamentos (nome_dept) values (%s)", ('RH',))
    cursor.execute("delete from empregados where id_emp = %s",(7,))
    cursor.execute("update empregados set pr_nome = %s where id_emp = %s ",('Fernanda Lima da Silva',8))
    
    
    conn.commit()
    print("Empregados apagados com sucesso!")

except Exception as e:
    print("Erro ao inserir empregados:", e)
    conn.rollback()

if cursor:
    cursor.close()
if conn:
    conn.close()