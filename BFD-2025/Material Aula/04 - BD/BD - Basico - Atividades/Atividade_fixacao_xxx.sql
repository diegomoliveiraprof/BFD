--Banco de dados de compras


-- Tabela que armazena os dados dos clientes
CREATE TABLE cliente (
    cpf INTEGER PRIMARY KEY, -- CPF como identificador único do cliente
    nome VARCHAR(150) NOT NULL, -- Nome completo do cliente
    email VARCHAR(150), -- E-mail do cliente (opcional)
    telefone VARCHAR(15) -- Telefone de contato
);

-- Tabela que armazena os produtos disponíveis para venda
CREATE TABLE produto (
    id_produto SERIAL PRIMARY KEY, -- Identificador único do produto (gerado automaticamente)
    descricao VARCHAR(100) NOT NULL, -- Descrição do produto
    quantidade_estoque INTEGER -- Quantidade disponível em estoque
);

-- Tabela que registra os pedidos realizados pelos clientes
CREATE TABLE pedidos (
    id_pedido SERIAL PRIMARY KEY, -- Identificador único do pedido (gerado automaticamente)
    data_pedido DATE NOT NULL, -- Data em que o pedido foi realizado
    valor_pedido NUMERIC(10,2) NOT NULL, -- Valor total do pedido
    id_cliente INTEGER NOT NULL, -- Referência ao cliente que fez o pedido
    FOREIGN KEY (id_cliente) REFERENCES cliente(cpf) -- Chave estrangeira para cliente
);

-- Tabela intermediária que relaciona produtos aos pedidos
-- Permite registrar múltiplos produtos por pedido e múltiplos pedidos por produto
CREATE TABLE produto_pedido (
    id_produto_pedido SERIAL PRIMARY KEY, -- Identificador único do item do pedido
    id_pedido INTEGER NOT NULL, -- Referência ao pedido
    id_produto INTEGER NOT NULL, -- Referência ao produto
    quantidade INTEGER, -- Quantidade do produto nesse pedido
    valor_unit NUMERIC(6,2), -- Valor unitário do produto no momento da venda
    FOREIGN KEY (id_pedido) REFERENCES pedidos(id_pedido), -- Chave estrangeira para pedidos
    FOREIGN KEY (id_produto) REFERENCES produto(id_produto) -- Chave estrangeira para produto
);

--Populando as tabelas
INSERT INTO cliente (cpf, nome, email, telefone) VALUES
(101, 'Ana Souza', 'ana@email.com', '6199991001'),
(102, 'Bruno Lima', 'bruno@email.com', '6199992002'),
(103, 'Carla Mendes', 'carla@email.com', '6199993003');

INSERT INTO produto (descricao, quantidade_estoque) VALUES
('Caneta Azul', 500),
('Caderno Universitário', 200),
('Mochila Escolar', 100);

INSERT INTO pedidos (data_pedido, valor_pedido, id_cliente) VALUES
('2025-09-20', 75.00, 101),
('2025-09-21', 45.00, 102),
('2025-09-22', 120.00, 103);

INSERT INTO produto_pedido (id_pedido, id_produto, quantidade, valor_unit) VALUES
(1, 1, 5, 5.00),   -- Pedido 1, Caneta Azul
(1, 2, 2, 15.00),  -- Pedido 1, Caderno
(2, 2, 3, 15.00),  -- Pedido 2, Caderno
(3, 3, 2, 60.00);  -- Pedido 3, Mochila


-- Listar todos os pedidos com nome do cliente
SELECT 
    p.id_pedido,
    p.data_pedido,
    p.valor_pedido,
    c.nome AS cliente
FROM pedidos p
JOIN cliente c ON p.id_cliente = c.cpf;


-- Listar os produtos de cada pedido com quantidade e valor unitário
SELECT 
    pp.id_pedido,
    pr.descricao AS produto,
    pp.quantidade,
    pp.valor_unit
FROM produto_pedido pp
JOIN produto pr ON pp.id_produto = pr.id_produto;


-- Calcular o valor total de cada pedido com base nos itens
SELECT 
    pp.id_pedido,
    SUM(pp.quantidade * pp.valor_unit) AS total_calculado
FROM produto_pedido pp
GROUP BY pp.id_pedido;


-- Total de compras por cliente
SELECT 
    c.nome,
    SUM(p.valor_pedido) AS total_compras
FROM cliente c
JOIN pedidos p ON c.cpf = p.id_cliente
GROUP BY c.nome;


-- Produtos mais vendidos (por quantidade)
SELECT 
    pr.descricao,
    SUM(pp.quantidade) AS total_vendido
FROM produto_pedido pp
JOIN produto pr ON pp.id_produto = pr.id_produto
GROUP BY pr.descricao
ORDER BY total_vendido DESC;


-- Estoque atual dos produtos
SELECT 
    id_produto,
    descricao,
    quantidade_estoque
FROM produto;


-- Calcular o valor total de cada pedido com base nos itens
SELECT 
    pp.id_pedido,
    SUM(pp.quantidade * pp.valor_unit) AS total_calculado
FROM produto_pedido pp
GROUP BY pp.id_pedido;

-- Total de compras por cliente
SELECT 
    c.nome,
    SUM(p.valor_pedido) AS total_compras
FROM cliente c
JOIN pedidos p ON c.cpf = p.id_cliente
GROUP BY c.nome;