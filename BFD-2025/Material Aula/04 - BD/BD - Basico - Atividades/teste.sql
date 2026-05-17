departamento
(id		 integer 	PRIMARY KEY,
 nome 	 varchar(30) 	NOT NULL,
 regiao    integer 	REFERENCES regiao(id));


 -- Pessoa 1: sem cônjuge
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Ana Souza', '6199991001', '1234567890001', 'F', NULL);

-- Pessoa 2: sem cônjuge
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Carlos Lima', '6199991002', '1234567890002', 'M', NULL);

-- Pessoa 3: casado com Pessoa 4
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Fernanda Alves', '6199991003', '1234567890003', 'F', NULL); -- conjuge_id será atualizado depois

-- Pessoa 4: casado com Pessoa 3
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('João Alves', '6199991004', '1234567890004', 'M', NULL); -- conjuge_id será atualizado depois

-- Pessoa 5: sem cônjuge
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Mariana Costa', '6199991005', '1234567890005', 'F', NULL);

SELECT * FROM tb_pessoa;

-- Atualiza Fernanda com João como cônjuge
UPDATE TB_PESSOA
SET conjuge_id = (SELECT codigo FROM TB_PESSOA WHERE nome = 'João Alves')
WHERE nome = 'Fernanda Alves';

-- Atualiza João com Fernanda como cônjuge
UPDATE TB_PESSOA
SET conjuge_id = (SELECT codigo FROM TB_PESSOA WHERE nome = 'Fernanda Alves')
WHERE nome = 'João Alves';

-- Select
SELECT * FROM tb_pessoa;


ALTER TABLE tb_pessoa ADD COLUMN casado BOOLEAN;
ALTER table tb_pessoa
ALTER COLUMN casado set NOT NULL;
ALTER TABLE tb_pessoa DROP COLUMN casado;

ALTER TABLE tb_pessoa
   ALTER COLUMN nome TYPE varchar(100),
   ALTER COLUMN cpf TYPE char(11);


-- Insert siglas dos estados
INSERT INTO estado (sigla) VALUES ('SP');
INSERT INTO estado (sigla) VALUES ('RJ');
SELECT * FROM estado;

-- Supondo que SP recebeu id_estado = 1 e RJ = 2
INSERT INTO distribuidores (nome, cidade, endereco, id_estado)
VALUES ('Distribuidora Paulista', 'São Paulo', 'Av. das Indústrias, 1000', 1);

INSERT INTO distribuidores (nome, cidade, endereco, id_estado)
VALUES ('Distribuidora Carioca', 'Rio de Janeiro', 'Rua do Comércio, 200', 2);
SELECT * FROM distribuidores;

SELECT 
  d.id_distribuidor,
  d.nome AS nome_distribuidor,
  d.cidade,
  d.endereco,
  e.sigla AS estado_sigla
FROM 
  distribuidores d
JOIN 
  estado e ON d.id_estado = e.id_estado;




TRUNCATE TABLE <nome da tabela>;

TRUNCATE TABLE distribuidores RESTART IDENTITY CASCADE;

SELECT * FROM distribuidores;
SELECT * FROM estado;


INSERT INTO estado (sigla) VALUES ('DF');
SELECT * FROM estado;
INSERT INTO distribuidores (nome, cidade, endereco, id_estado)
VALUES ('Distribuidora Distrital', 'Distrito Federal', 'SQN, 106', 3);
SELECT * FROM distribuidores;

	INSERT INTO departamento (id,regiao)
	VALUES (1, 1);

    INSERT INTO departamento 
	VALUES (1, ‘VENDA’, NULL);

    INSERT INTO departamento 
	VALUES (1, ‘VENDA’, ’’);


CREATE TABLE contacts(
	id_cont SERIAL PRIMARY KEY,
	first_name VARCHAR(50) NOT NULL,
	last_name VARCHAR(50) NOT NULL,
	email VARCHAR(50) NOT NULL UNIQUE
);

INSERT INTO contacts (first_name, last_name, email)
VALUES
	('John', 'Doe','joh@email.com'),
	('Jane', 'Smith','jane@email.com'),
	('Bob', 'Johnson','bob@email.com'),
	('Joe', 'Bosh','Joe@email.com');

SELECT * FROM contacts;


UPDATE 	tabela 
SET		coluna = valor
WHERE condição;

UPDATE produtos
SET preco = 29.99,
    estoque = estoque - 1
WHERE id = 42;



UPDATE distribuidores
SET nome = 'DF-Distribuição',
	endereco = 'SQS, 203'
WHERE id_distribuidor = 1;

UPDATE TB_PESSOA
SET conjuge_id = (SELECT codigo FROM TB_PESSOA WHERE nome = 'João Alves')
WHERE nome = 'Fernanda Alves';

-- Atualiza João com Fernanda como cônjuge
UPDATE TB_PESSOA
SET conjuge_id = (SELECT codigo FROM TB_PESSOA WHERE nome = 'Fernanda Alves')
WHERE nome = 'João Alves';



DELETE [FROM] table
[WHERE condição];


DELETE FROM especialidade  WHERE 	nome='DENTISTA';




SELECT empregados.pr_nome, departamentos.nome_dept
FROM empregados, departamentos
WHERE empregados.id_dept = departamentos.id_dept;


SELECT empregados.pr_nome, empregados.sexo, departamentos.nome_dept
FROM empregados, departamentos
WHERE empregados.id_dept = departamentos.id_dept
AND empregados.sexo = 'M';


SELECT * FROM table1, table2;

SELECT * FROM 
	table1 INNER JOIN table2 ON table1.id=table2.id;

SELECT * FROM
	 table1 LEFT JOIN table2 ON table1.id=table2.id;

SELECT * FROM
	 table1 RIGHT JOIN table2 ON table1.id=table2.id;


cintes
id_cliente
nome

pedidos
id_cliente
valor

-- criando tabelas
CREATE TABLE clientes(
	id_cliente SERIAL PRIMARY KEY,
	nome VARCHAR(100) NOT NULL
);

CREATE TABLE pedidos(
	id_pedido SERIAL PRIMARY KEY,
	id_cliente INT REFERENCES clientes(id_cliente),
	valor DECIMAL(10,2) NOT NULL
);

-- inserindo dados
INSERT INTO clientes (nome) VALUES ('Ana'), ('Bruno'), ('Carla');
INSERT INTO pedidos (id_cliente, valor) 
VALUES 
(1, 100.00), (2, 250.00), (1, 150.00), (null, 90.00);


SELECT 
  c.id_cliente,
  c.nome AS nome_cliente,
  p.id_pedido,
  p.valor AS valor_pedido
FROM 
  clientes c
INNER JOIN 
  pedidos p ON c.id_cliente = p.id_cliente	;



SELECT c.nome, p.valor
FROM clientes c
RIGHT JOIN pedidos p 
ON c.id_cliente = p.id_cliente;

SELECT c.nome, p.valor
FROM clientes c
LEFT JOIN pedidos p 
ON c.id_cliente = p.id_cliente;


CREATE TABLE cad_clientes (
    nome VARCHAR(100)
);

CREATE TABLE cad_funcionarios (
    nome VARCHAR(100)
);

INSERT INTO cad_clientes (nome) VALUES ('Ana'), ('Bruno'), ('Carla');
INSERT INTO cad_funcionarios (nome) VALUES ('Daniel'), ('Bruno'), ('Eva');

SELECT nome FROM cad_clientes
UNION
SELECT nome FROM cad_funcionarios ORDER BY nome;

SELECT nome FROM clientes
WHERE id_cliente IN ( SELECT id_cliente FROM pedidos );


SELECT nome, ( 
	SELECT COUNT(*) FROM pedidos 
	WHERE pedidos.id_cliente = clientes.id_cliente
	) 
AS total_pedidos FROM clientes;

SELECT media.valor_medio
FROM (
    SELECT AVG(valor) AS valor_medio
    FROM pedidos
) AS media;

SELECT nome FROM clientes WHERE id_cliente IN ( 
	SELECT id_cliente FROM pedidos 
	GROUP BY id_cliente HAVING SUM(valor) > 200 );



CREATE TABLE categorias (
    id_categoria SERIAL PRIMARY KEY,
    nome VARCHAR(50) NOT NULL
);

CREATE TABLE veiculos (
    id_veiculo SERIAL PRIMARY KEY,
    placa VARCHAR(10) NOT NULL,
    cor VARCHAR(20) NOT NULL,
    ano INT NOT NULL,
    id_categoria INT REFERENCES categorias(id_categoria)
);


-- Categorias
INSERT INTO categorias (nome) VALUES
('Sedan'),
('SUV'),
('Hatch'),
('Pickup'),
('Conversível');

-- Veículos
INSERT INTO veiculos (placa, cor, ano, id_categoria) VALUES
('ABC1234', 'Preta', 2015, 1),
('XYZ5678', 'Vermelha', 2013, 2),
('JKL9012', 'Branca', 2010, 3),
('MNO3456', 'Vermelha', 2013, 2),
('PQR7890', 'Preta', 2018, 4),
('RST1111', 'Azul', 2010, 2),
('RAB0001', 'Cinza', 2020, 2),
('RXY9991', 'Verde', 2019, 5),
('DEF2222', 'Preta', 2022, 2),
('GHI3333', 'Preta', 2021, 2),
('JKM4444', 'Preta', 2023, 2),
('LMN5555', 'Vermelha', 2013, 1);

SELECT * FROM veiculos;