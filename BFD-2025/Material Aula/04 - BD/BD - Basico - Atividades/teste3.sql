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
alter table estado rename column id_esado to id_estado;

alter table distribuidor rename column codigo to id_distribuidor;
alter table distribuidor alter column nome set not null;
alter table distribuidor rename column logradouro to cidade;
alter table distribuidor add column id_estado int;
alter table distribuidor add primary key (id_distribuidor);

alter table distribuidor rename to distribuidores;
alter table distribuidores alter column nome  type varchar(100) ;
select * from distribuidores;

alter table distribuidor
add constraint fk_id_estado
foreign key (id_estado) references estado (id_estado);

SELECT
  d.id_distribuidor, d.nome AS nome_distribuidor, d.cidade, d.endereco, e.sigla AS estado_sigla
FROM distribuidores d
JOIN estado e ON d.id_estado = e.id_estado; 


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



create table tb_pessoa(
	codigo serial primary key,
	nome varchar(100) not null,
	fone varchar(100),
	cpf char(11) unique not null,
	sexo char(1) check (sexo in ('F','M')),
	conjuge_id int,
	constraint fk_conjuge
	foreign key (conjuge_id) references tb_pessoa (codigo)
);

ALTER TABLE tb_pessoa
ADD CONSTRAINT conjuge_id_unique UNIQUE (conjuge_id);

drop table tb_pessoa;



 -- Pessoa 1: sem cônjuge
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Ana Souza', '6199991001', '12345678901', 'F', NULL);

-- Pessoa 2: sem cônjuge
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Carlos Lima', '6199991002', '12345678902', 'M', NULL);

-- Pessoa 3: casado com Pessoa 4
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Fernanda Alves', '6199991003', '12345678903', 'F', NULL);  

-- Pessoa 4: casado com Pessoa 3
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('João Alves', '6199991004', '12345678904', 'M', NULL); 

-- Pessoa 5: sem cônjuge
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Mariana Costa', '6199991005', '12345678905', 'F', NULL);

SELECT * FROM tb_pessoa;

UPDATE tb_pessoa SET conjuge_id = 4 WHERE codigo = 1;
UPDATE tb_pessoa SET conjuge_id = 1 WHERE codigo = 4;
SELECT * FROM tb_pessoa;


select * from estado;




SELECT 
  d.id_distribuidor, d.nome AS nome_distribuidor, d.cidade, d.endereco, e.sigla AS estado_sigla
FROM distribuidores d
JOIN estado e ON d.id_estado = e.id_estado; 


update distribuidores set id_estado = 1 where id_distribuidor = 2;
select * from distribuidores;

select * from distribuidores, estado;

select * from distribuidores, estado
where distribuidores.id_estado = estado.id_estado;

--teste



pip --version


Commands:
  install                     Install packages.
  lock                        Generate a lock file.
  download                    Download packages.
  uninstall                   Uninstall packages.
  freeze                      Output installed packages in requirements format.
  inspect                     Inspect the python environment.
  list                        List installed packages.

  python get-pip.py


--Criando tabelas
CREATE TABLE departamentos (
	id_dept SERIAL PRIMARY KEY,
	nome_dept VARCHAR(100) NOT NULL
);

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
	id_cargo INTEGER REFERENCES cargos (id_cargo),
	id_dept INTEGER REFERENCES departamentos (id_dept)
);

SELECT id_emp, matricula, pr_nome, sobre_nome, sexo, salario, comissao
FROM empregados

SELECT 
    e.pr_nome || ' ' || e.sobre_nome AS nome_funcionario,
    c.nome_cargo,
    d.nome_dept
FROM empregados e
JOIN cargos c ON e.id_cargo = c.id_cargo
JOIN departamentos d ON e.id_dept = d.id_dept;


INSERT INTO empregados (
    matricula, pr_nome, sobre_nome, sexo, salario, comissao, id_cargo, id_dept
) VALUES (
    1007, 'Inocêncio', 'Coitadinho da Silva', 'M', 5000.00, NULL, 4, 3
);

INSERT INTO empregados (
    matricula, pr_nome, sobre_nome, sexo, salario, comissao, id_cargo, id_dept
) VALUES (
    1008, 'Luciana', 'Ferraz', 'F', 3800.00, 200.00, 3, 1
);

INSERT INTO empregados (
    matricula, pr_nome, sobre_nome, sexo, salario, comissao, id_cargo, id_dept
) VALUES (



    1009, 'Eduardo', 'Pereira', 'M', 2500.00, NULL, 1, 4
);


DELETE FROM empregados WHERE id_emp = 12;
DELETE FROM empregados WHERE id_emp = 13;



UPDATE empregados
SET salario = 5500, comissao = 400
WHERE id_emp = 3;