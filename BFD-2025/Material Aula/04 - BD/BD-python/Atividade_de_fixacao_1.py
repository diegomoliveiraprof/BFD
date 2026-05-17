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

    # Criando o cursor
    cursor = conn.cursor()

    # Executando o SELECT com JOIN
    cursor.execute("""
        SELECT
            e.id_emp, e.matricula, e.pr_nome, e.sobre_nome, e.sexo,
            e.salario, e.comissao, c.nome_cargo, d.nome_dept
        FROM empregados e
        JOIN cargos c ON e.id_cargo = c.id_cargo
        JOIN departamentos d ON e.id_dept = d.id_dept;
    """)

    # Recuperando os dados
    resultados = cursor.fetchall()

    # Exibindo os resultados por índice
    for linha in resultados:
        print(f"ID: {linha[0]} | Matrícula: {linha[1]} | Nome: {linha[2]} {linha[3]} | Sexo: {linha[4]} | "
              f"Salário: R${linha[5]} | Comissão: R${linha[6]} | Cargo: {linha[7]} | Departamento: {linha[8]}")


except Exception as e:
    print("Erro ao consultar o banco:", e)

# Fechando conexões
if cursor:
    cursor.close()
if conn:
    conn.close()