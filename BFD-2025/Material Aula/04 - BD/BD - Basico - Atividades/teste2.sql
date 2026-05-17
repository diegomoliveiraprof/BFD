
CREATE TABLE TB_PESSOA (
 codigo SERIAL PRIMARY KEY,
 nome VARCHAR(35) NOT NULL,
 fone VARCHAR(15) NOT NULL,
 cpf CHAR(13) UNIQUE NOT NULL,
 sexo CHAR(1) CHECK (sexo IN ('F', 'M')),
 conjuge_id INTEGER,
 CONSTRAINT fk_conjuge FOREIGN KEY (conjuge_id) REFERENCES TB_PESSOA(codigo)
);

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

drop table tb_pessoa cascade;

ALTER TABLE tb_pessoa ADD COLUMN casado BOOLEAN;

ALTER table tb_pessoa
ALTER COLUMN casado set NOT NULL;

ALTER TABLE tb_pessoa DROP COLUMN casado;

ALTER TABLE tb_pessoa
   ALTER COLUMN nome TYPE varchar(100),
   ALTER COLUMN cpf TYPE char(11);


CREATE TABLE distribuidor(
    codigo SERIAL,
    nome VARCHAR(100) NOT NULL,
    logradouro VARCHAR(100),
    endereco VARCHAR(100)
);

CREATE TABLE estado(
    id_estado SERIAL PRIMARY KEY,
    sigla CHAR(2) NOT NULL
);

select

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


select * from tb_pessoa;

INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Ana Souza', '6199991001', '11111311111', 'F', NULL);

-- Pessoa 2: sem cônjuge
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Carlos Lima', '6199991002', '11114111111', 'M', NULL);

-- Pessoa 3: casado com Pessoa 4
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Fernanda Alves', '6199991003', '13111111111', 'F', NULL); -- conjuge_id será atualizado 

-- Pessoa 4: casado com Pessoa 3
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('João Alves', '6199991004', '11111116111', 'M', NULL); -- conjuge_id será atualizado depois

-- Pessoa 5: sem cônjuge
INSERT INTO TB_PESSOA (nome, fone, cpf, sexo, conjuge_id)
VALUES ('Mariana Costa', '6199991005', '11113211111', 'F', NULL);

select * from tb_pessoa;

-- Atualiza Fernanda com João como cônjuge
UPDATE TB_PESSOA
SET conjuge_id = 3
WHERE nome = 'Carlos Lima';




UPDATE TB_PESSOA
SET conjuge_id = 4
WHERE nome = 'Ana Souza';

DELETE [FROM]  	table
[WHERE     		condição];

CREATE TABLE ESPECIALIDADE (
   id SERIAL,
   nome varchar(20) NOT NULL,
   PRIMARY KEY (id)
);

INSERT INTO ESPECIALIDADE (nome) VALUES ('OFTALMOLOGISTA');
INSERT INTO ESPECIALIDADE (nome) VALUES ('DENTISTA');
INSERT INTO ESPECIALIDADE (nome) VALUES ('CLINICO');

SELECT * FROM ESPECIALIDADE;


DELETE FROM especialidade  WHERE 	nome='DENTISTA';
DELETE FROM especialidade; 

DELETE FROM estado WHERE id_estado = 3;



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

--TRUNCATE TABLE estado RESTART IDENTITY CASCADE;

select * from estado
;


insert into estado (sigla) values('DF'),('SP'), ('MG'), ('CE');
select *from distribuidores;

insert into distribuidores (nome, cidade, endereco) 
values 
('SP-Distri', 'São Paulo', 'Rua bla, 100'),('DF-Distri', 'Brasília', 'Quadra bla, 100'),
('CE-Distri', 'Fortaleza', 'Bairro bla, 100'),('DF-Distri2', 'Brasília', 'Quadra bla, 101');

update distribuidores
set id_estado = (select id_estado from estado where sigla='DF') where nome= 'DF-Distri';

update distribuidores
set id_estado = 2 where id_distribuidor = 1;
update distribuidores
set id_estado = 4 where id_distribuidor = 3;
update distribuidores
set id_estado = 1 where id_distribuidor = 4;

delete from distribuidores where id_distribuidor = 4;


select
	d.id_distribuidor,
	d.nome as nome_distri,
	d.cidade,
	d.endereco,
	e.sigla as estado
from distribuidores d
join estado e on e.id_estado = d.id_estado;
