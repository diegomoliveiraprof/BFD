--criando tabelas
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

alter table distribuidor rename column codigo to id_distribuidor;
alter table distribuidor alter column nome set not null;
alter table distribuidor rename column logradouro to cidade;
alter table distribuidor add column id_estado int;
alter table distribuidor add primary key (id_distribuidor);

alter table distribuidor
add constraint fk_id_estado
foreign key (id_estado) references estado (id_estado);

alter table distribuidor rename to distribuidores;



--limpando as tabelas
TRUNCATE TABLE  distribuidores RESTART IDENTITY CASCADE;
TRUNCATE TABLE estado RESTART IDENTITY CASCADE;

--verificando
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

--inserindo em estado
insert into estado (sigla) values('DF'),('SP'), ('MG'), ('CE');
select *from distribuidores;

--inserindo em distribuidores
insert into distribuidores (nome, cidade, endereco, id_estado) 
values 
('SP-Distri', 'São Paulo', 'Rua bla, 100',2),('DF-Distri', 'Brasília', 'Quadra bla, 100',1),
('CE-Distri', 'Fortaleza', 'Bairro bla, 100',4),('DF-Distri2', 'Brasília', 'Quadra bla, 101',1);

--atualizando
update distribuidores
set id_estado = (select id_estado from estado where sigla='DF') where nome= 'DF-Distri';

update distribuidores
set id_estado = 2 where id_distribuidor = 1;
