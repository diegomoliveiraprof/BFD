CREATE TABLE ESPECIALIDADE (
  	id   	serial,
  	nome  character varying NOT NULL,
  	PRIMARY KEY (id)
);
CREATE TABLE ESPECIALIDADE (
  	id   	serial,
  	nome  character varying NOT NULL,
  	PRIMARY KEY (id)
);

INSERT INTO ESPECIALIDADE (nome) VALUES ('OFTALMOLOGISTA');

INSERT INTO ESPECIALIDADE (nome) VALUES ('CARDIOLOGISTA');

DROP TABLE nome_da_tabela CASCADE;

ALTER TABLE distribuidores ADD COLUMN endereco varchar(30);

ALTER TABLE distribuidores DROP COLUMN endereco;

ALTER TABLE distribuidores
    ALTER COLUMN endereco TYPE varchar(80),
    ALTER COLUMN nome TYPE varchar(100);

ALTER TABLE distribuidores RENAME COLUMN endereco TO cidade;

ALTER TABLE distribuidores
ALTER COLUMN logradouro SET NOT NULL;

ALTER TABLE distribuidores
ADD CONSTRAINT fk_endereco
FOREIGN KEY (endereco)
REFERENCES enderecos (endereco);

ALTER TABLE distribuidores ADD PRIMARY KEY (id_dist);

TRUNCATE TABLE <nome da tabela>;

TRUNCATE TABLE nome_da_tabela RESTART IDENTITY CASCADE;



SELECT [DISTINCT] (*, coluna [alias])
FROM    tabela
[WHERE condição]
[ORDER BY  {coluna, exp} [ASC|DESC]];



--Seleciona todos os dados de todas as colunas da tabela de Departamento:

SELECT * FROM Departamento;


--Seleciona todos os dados da coluna nome na tabela de distribuidores:

SELECT nome FROM distribuidores;




SELECT nome_emp, salario*12  as "Salario Anual"  
FROM empregados;



SELECT nome_emp, ROUND( salario*12 + salario + salario/3, 2 )   
AS "Salario Anual" FROM empregados;

SELECT pr_nome || sobre_nome  "Nome do empregado" FROM empregados;

SELECT pr_nome || ' ' || sobre_nome  "Nome do empregado" FROM empregados;

SELECT sexo FROM empregados;

SELECT DISTINCT sexo FROM empregados;


SELECT pr_nome FROM empregados ORDER BY pr_nome;

SELECT pr_nome, salario*12 AS "Salario Anual" FROM empregados ORDER BY 2;
ou
SELECT pr_nome, salario*12 AS "Salario Anual" FROM empregados ORDER BY salario;

SELECT pr_nome, id_dept, salario  
FROM empregados ORDER BY id_dept, salario desc;

SELECT pr_nome FROM empregados WHERE sexo = 'M';
SELECT pr_nome FROM empregados WHERE sexo = 'F';


SELECT coluna, group_function
       FROM tabela
    [WHERE condição]
[GROUP BY expressão]
   [HAVING condição do grupo]
[ORDER BY colunas] 


SELECT nome_dept, salario
FROM empregados
WHERE salario > 5000;

SELECT id_dept, AVG(salario) AS media
FROM empregados
GROUP BY id_dept
HAVING AVG(salario) > 5000;


SELECT genero , SUM(quant) AS Total FROM livros
GROUP BY genero;

SELECT genero , SUM(quant) AS Total FROM livros
GROUP BY genero HAVING SUM(quant) > 3;



CREATE TABLE produtos (
  id_produto SERIAL PRIMARY KEY,
  nome_prod text NOT NULL,
  preco NUMERIC(10,2) NOT NULL,
  qt_estoque INT NOT NULL
);

INSERT INTO produtos (nome_prod, preco, qt_estoque) 
VALUES
('Camiseta Básica', 49.90, 100),
('Tênis Esportivo', 199.99, 50),
('Mochila Escolar', 89.50, 75),
('Fone de Ouvido', 129.00, 40),
('Relógio Digital', 159.90, 30);

SELECT * FROM produtos;

SELECT * FROM distribuidores;

UPDATE distribuidores
SET nome = 'DF-Distribuição',
WHERE id_distribuidor = 1;

SELECT * FROM distribuidores;




create table distribuidor(
	codigo serial,
	nome varchar(10),
	logradouro varchar(100),
	endereco varchar(100)
);
Create table estado(
	id_estado serial primary key,
	sigla char(2) not null
);

-- Insert em estado
INSERT INTO estado (sigla) VALUES ('SP');
INSERT INTO estado (sigla) VALUES ('RJ');
SELECT * FROM estado

-- Insert em distribuidores
-- Supondo que SP recebeu id = 1 e RJ = 2
INSERT INTO distribuidores (nome, cidade, endereco, id_estado)
VALUES ('Distribuidora Paulista', 'São Paulo', 'Av. das Insdústrias, 100', 2);

INSERT INTO distribuidores (nome, cidade, endereco, id_estado)
VALUES ('Distribuidora Carioca', 'Rio de Janeiro', 'Rua do Comércio, 200', 2);
SELECT * FROM distribuidores;

SELECT 
  d.id_distribuidor, d.nome AS nome_distribuidor, d.cidade, d.endereco, e.sigla AS estado_sigla
FROM distribuidores d
JOIN estado e ON d.id_estado = e.id_estado; 



alter table distribuidor rename column codigo to id_distribuidor;
alter table distribuidor alter column nome set not null;
alter table distribuidor rename column logradouro to cidade;
alter table distribuidor add column id_estado int;
alter table distribuidor add primary key (id_distribuidor);

alter table distribuidor
add constraint fk_id_estado
foreign key (id_estado) references estado (id_estado);

alter table distribuidor rename to distribuidores;

SELECT
  d.id_distribuidor, d.nome AS nome_distribuidor, d.cidade, d.endereco, e.sigla AS estado_sigla
FROM distribuidores d
JOIN estado e ON d.id_estado = e.id_estado; 


ALTER TABLE tb_pessoa
ADD CONSTRAINT tb_pessoa_conjuge_id_unique UNIQUE (conjuge_id);


ALTER TABLE tb_pessoa
ADD UNIQUE (conjuge_id);


UPDATE tb_pessoa SET conjuge_id = 4 WHERE codigo = 1;
UPDATE tb_pessoa SET conjuge_id = 1 WHERE codigo = 4;
SELECT * FROM tb_pessoa;



select * from distribuidores, estado;


select * from distribuidores, estado
where distribuidores.id_estado = estado.id_estado;




INSERT INTO cargos (nome_cargo)
VALUES ('Analista de Dados');

INSERT INTO departamentos (nome_dept)
VALUES ('Pesquisa e Desenvolvimento');

DELETE FROM empregados
WHERE id_emp =14; --verificar ID na tabela

UPDATE empregados
SET pr_nome = 'João Paulo' Where id_emp = 1;


SELECT * FROM posts WHERE publicado = TRUE;