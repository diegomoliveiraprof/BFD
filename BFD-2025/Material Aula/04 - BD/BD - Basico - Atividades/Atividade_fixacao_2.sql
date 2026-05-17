--Atividade de fixação 2

--Criando tabelas
CREATE TABLE departamentos (
	id_dept SERIAL PRIMARY KEY,
	nome_dept VARCHAR(100)
);

ALTER table departamentos
ALTER COLUMN nome_dept set NOT NULL;

CREATE TABLE cargos (
	id_cargo SERIAL PRIMARY KEY,
	nome_cargo VARCHAR(100) NOT NULL
);

CREATE TABLE empregados(
	id_emp SERIAL PRIMARY KEY,
	matricula INTEGER NOT NULL,
	pr_nome VARCHAR(50) NOT NULL,
	sobre_nome VARCHAR(50) NOT NULL,
	sexo VARCHAR(100),
	salario NUMERIC(10,2),
	comissao NUMERIC(10,2),
	id_cargo INTEGER,
	id_dept INTEGER,
CONSTRAINT fk_id_cargo FOREIGN KEY (id_cargo) REFERENCES cargos (id_cargo),
CONSTRAINT fk_id_dept FOREIGN KEY (id_dept) REFERENCES departamentos (id_dept)
);

--populando tabelas

--departamentos

INSERT INTO departamentos (nome_dept) VALUES ('Vendas'),('TI'), ('Gerencia'),('Atendimento');
SELECT * FROM departamentos;

INSERT INTO cargos (nome_cargo) VALUES ('Atendente'),('Tecnico TI'),('Vendedor'),('Contador'),('Gerente de Vendas');
SELECT * FROM cargos;


--empregados

INSERT INTO empregados (matricula, pr_nome, sobre_nome, sexo, salario, comissao, id_cargo, id_dept)
VALUES (1001, 'João', 'Silva', 'M', 4500.00, NULL, 2, 2); -- 'Tecnico TI, TI

INSERT INTO empregados (matricula, pr_nome, sobre_nome, sexo, salario, comissao, id_cargo, id_dept)
VALUES (1002, 'Maria', 'Oliveira', 'F', 7000.00, NULL, 5, 3); -- Gerente, Gerencia

INSERT INTO empregados (matricula, pr_nome, sobre_nome, sexo, salario, comissao, id_cargo, id_dept)
VALUES (1003, 'Carlos', 'Souza', 'M', 3000.00, 300.00, 3, 1); -- Vendedor, Vendas

INSERT INTO empregados (matricula, pr_nome, sobre_nome, sexo, salario, comissao, id_cargo, id_dept)
VALUES (1004, 'Fernanda', 'Lima', 'F', 12000.00, NULL, 4, 3); -- Contador, Gerencia

INSERT INTO empregados (matricula, pr_nome, sobre_nome, sexo, salario, comissao, id_cargo, id_dept)
VALUES (1005, 'Bruna', 'Costa', 'F', 1500.00, NULL, 2, 2); -- 'Tecnico TI, TI

INSERT INTO empregados (matricula, pr_nome, sobre_nome, sexo, salario, comissao, id_cargo, id_dept)
VALUES (1006, 'Rafael', 'Mendes', 'M', 3200.00, 250.00, 1, 4); -- Atendente, Atendimento

--visualizando

SELECT 
  e.id_emp,
  e.matricula,
  pr_nome,
  e.sobre_nome, 
  sexo,
  e.salario,
  e.comissao,
  c.nome_cargo,
  d.nome_dept
FROM 
  empregados e
JOIN 
  cargos c ON e.id_cargo = c.id_cargo
JOIN 
  departamentos d ON e.id_dept = d.id_dept;