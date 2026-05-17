-- Atividade de Fixação 4

-- Criação das tabelas
-- Categorias
CREATE TABLE categorias (
    id_categoria SERIAL PRIMARY KEY,
    nome VARCHAR(50) NOT NULL
);

-- Veículos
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

-- Consultas SQL

-- a) Todos os veículos cadastrados
SELECT * FROM veiculos;

-- b) Todas as categorias ordenadas pelo nome
SELECT * FROM categorias ORDER BY nome;

-- c) Veículos da cor preta
SELECT * FROM veiculos WHERE cor = 'Preta';

-- d) Veículos da cor vermelha e do ano de 2013 ordenados pelo ano
SELECT * FROM veiculos
WHERE cor = 'Vermelha' AND ano = 2013
ORDER BY ano;

-- e) Veículos com placa que começa com "R" e termina com "1"
SELECT * FROM veiculos
WHERE placa LIKE 'R%1';

-- f) Quantidade de veículos cadastrados
SELECT COUNT(*) AS total_veiculos FROM veiculos;

-- g) Placa dos veículos e nome da categoria
SELECT v.placa, c.nome AS categoria
FROM veiculos v
JOIN categorias c ON v.id_categoria = c.id_categoria;

-- h) Placa e nome da categoria dos veículos do ano de 2010
SELECT v.placa, c.nome AS categoria
FROM veiculos v
JOIN categorias c ON v.id_categoria = c.id_categoria
WHERE v.ano = 2010;

-- i) Nome das categorias e quantidade de veículos por categoria
SELECT c.nome AS categoria, COUNT(v.id_veiculo) AS total_veiculos
FROM categorias c
LEFT JOIN veiculos v ON c.id_categoria = v.id_categoria
GROUP BY c.nome;

-- j) Placas e cores dos veículos da categoria "SUV"
SELECT v.placa, v.cor
FROM veiculos v
JOIN categorias c ON v.id_categoria = c.id_categoria
WHERE c.nome = 'SUV';

-- k) Categorias com mais de 2 veículos cadastrados
SELECT c.nome AS categoria, COUNT(v.id_veiculo) AS total_veiculos
FROM categorias c
JOIN veiculos v ON c.id_categoria = v.id_categoria
GROUP BY c.nome
HAVING COUNT(v.id_veiculo) > 2;
