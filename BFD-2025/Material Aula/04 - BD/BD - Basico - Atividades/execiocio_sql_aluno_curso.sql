/* 
Criar tabelas para alunos de cursos.
Inserir 5 alunos sem especificar curso.
Inserir 2 cursos.
Cursos podem ter vários alunos.
Aluno só pode ser vinculado a um curso.

Consultar tabelas indidividualmente.
Consultar tabela aluno combinada com cursos para mostrar o curso que aluno está vinculado.
Vincular alunos aos cursos.
Consultar tabela aluno combinada com cursos para mostrar o curso que aluno está vinculado.
Adicionar mais um curso.
Adricionar pelo menos mais um aluno sem curso.
Consultar tabela aluno combinada com cursos para mostrar o curso que aluno está vinculado.
Vincular aluno novo ao curso novo.
Consultar tabela aluno combinada com cursos para mostrar o curso que aluno está vinculado.

*/
-- Tabela de cursos
CREATE TABLE cursos (
  id_curso SERIAL PRIMARY KEY,
  nome VARCHAR(100) NOT NULL
);

-- Tabela de alunos
CREATE TABLE aluno (
  id_aluno SERIAL PRIMARY KEY,
  email VARCHAR(100) NOT NULL,
  nome VARCHAR(100) NOT NULL,
  id_curso INT,
  CONSTRAINT fk_curso FOREIGN KEY (id_curso) REFERENCES cursos(id_curso)
);

-- Inserindo alunos
INSERT INTO aluno (email, nome) VALUES
('ana.lima@email.com', 'Ana Lima'),
('bruno.souza@email.com', 'Bruno Souza'),
('carla.mendes@email.com', 'Carla Mendes'),
('daniel.oliveira@email.com', 'Daniel Oliveira'),
('elisa.ferreira@email.com', 'Elisa Ferreira');

-- Listando alunos
SELECT * FROM aluno;

INSERT INTO cursos (nome) values ('Python POO','Banco de Dados');

-- Listando cursos
SELECT * FROM cursos;

-- Listando alunos combinados com cursos
SELECT 
  aluno.id_aluno,
  aluno.nome AS nome_aluno,
  aluno.email,
  cursos.nome AS nome_curso,
  cursos.id_curso
FROM aluno
LEFT JOIN cursos ON aluno.id_curso = cursos.id_curso;

-- Atualizando aluno para adicionar curso
UPDATE aluno SET id_curso = 1 WHERE aluno.id_aluno= 1;