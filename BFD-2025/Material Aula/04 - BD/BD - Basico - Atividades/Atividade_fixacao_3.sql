--Atividade de fixação 3
create table livros(

	id_livro serial primary key,
	titulo varchar(100) not null unique,
	genero varchar(100) not null
);
alter  table livros add column quant integer;


insert into livros (titulo, genero, quant) values ('livro1','aventura',4);
insert into livros (titulo, genero, quant) 
values 
('livro2','fantasia',5),
('livro3','romance',2), ('livro4','aventura',3), 
('livro5','fantasia',3), ('livro6','romance',1);

select * from livros;

SELECT genero , SUM(quant) AS Total FROM livros
GROUP BY genero;

SELECT genero , SUM(quant) AS Total FROM livros
GROUP BY genero HAVING SUM(quant) > 3;

SELECT  ROUND(AVG(salario),2)  AS "Média Salarial",
	    SUM(salario) AS "Soma dos salários",
	    MIN(salario)  AS "Menor Salario",
        MAX(salario)  AS "Maior Salário"
 FROM  empregados;


 SELECT COUNT (*) FROM empregados
 WHERE sexo = 'M';


SELECT  id_cargo, ROUND( AVG(salario),2 ) "Média Salarial"
FROM  empregados GROUP BY id_cargo ORDER BY id_cargo;