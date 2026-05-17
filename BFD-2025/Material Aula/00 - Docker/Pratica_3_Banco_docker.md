# Prática 3 - Banco de Dados PostgreSQL.

## Objetivos

- Configuração de um container com banco de dados PostgreSQL.
  - Executar o container e testar o acesso ao serviço pgAdmin4.
  - Demonstrar o acesso ao banco via mapeamento de portas com o hospedeiro.
  - Demonstrar o uso de volumes para garantir a persistência dos dados.


## Prática

### Verificando o ambiente

Verificar se o docker está ativo e se existem containers rodando.
```bash
docker ps -a     # todos os containers (inclusive parados)
```
Saída:

![alt text](<Captura de tela 2025-10-07 081720.png>)

Verificar as imagens disponíveis localmente.
```bash
docker images    # lista as imagens locais
```
![alt text](<Captura de tela 2025-10-07 081804.png>)

### Baixando imagem
Vamos baixar do docker hub, uma imagem de um serviço de banco de dados, neste caso o PostgreSQL. Ao realizar a busca no site do docker hub é possível identificar que a imagem se chama `postgres`.


link da imagem no docker hub:
```html
https://hub.docker.com/_/postgres
```

```bash
docker pull postgres  # download da imagem postgres.

docker images
```
![alt text](<Captura de tela 2025-10-08 141937.png>)

Após o download da imagem é possível visualizar que ela se encontra disponível localmente. Agora podemos criar um container com ela.

## Configurando 
**Executando o container**

Vamos executar o container com algumas opções.

```bash
docker run -dit --name meu_banco -p 5432:5432 -e POSTGRES_PASSWORD=aluno postgres

docker ps
```
![alt text](<Captura de tela 2025-10-08 142157.png>)

Na saída podemos verificar que:

- Criamos um container da imagem postgres;
- Fornecemos um nome personalizado com a opção `--name`;
- Mapeamos a porta 5432 interna (container) para a porta 5432 externa (hospedeiro), para tornar o serviço acessível externamente;
- Com o parâmetro `POSTGRES_PASSWORD` informamos uma senha para acesso a ao banco, neste caso `aluno`.
- Verificamos que o container está executando.

**Testando**

Como se trata de um serviço de banco de dados PostgreSQL, o acesso pode ser testado utilizando uma ferramenta de administração específica para esse tipo de banco. Existem diversas opções disponíveis no mercado, mas neste caso utilizaremos o pgAdmin4, uma das mais populares e bem documentadas.

Como a porta interna do serviço foi mapeada para a porta externa do hospedeiro `-p 5432:5432`, o acesso serviço é feito usando o endereço local do hospedeiro, e o numero da porta externa do serviço `localhost`, `5432`.



link para download do pgAdmin4:
```bash
https://www.pgadmin.org/download/
```

Com o pgAdmin instalado, podemos criar a conexão com o banco executado no container.

![alt text](<Captura de tela 2025-10-08 143237.png>)




![alt text](<Captura de tela 2025-10-08 143342.png>)

Informamos o endereço do host, neste caso `localhost` e a senha criada na execução do container, neste caso `aluno` .

![alt text](<Captura de tela 2025-10-08 143705.png>)

Agora que conexão foi estabelecida já é possível criar tabelas e realizar outras operações no banco.


**Inserindo dados no banco**

Podemos usar a ferramente de Query Tool para executar comandos SQL no banco. 
Inserindo dados para testes.

Código de teste:
```sql
CREATE TABLE pessoas (
  id SERIAL PRIMARY KEY,
  nome VARCHAR(100) NOT NULL,
  sobrenome VARCHAR(100) NOT NULL,
  cpf VARCHAR(14) UNIQUE NOT NULL,
  telefone VARCHAR(20),
  endereco TEXT
);
INSERT INTO pessoas (nome, sobrenome, cpf, telefone, endereco)
VALUES ('Ana', 'Silva', '123.456.789-00', '(61) 91234-5678', 'Rua das Flores, 123');

INSERT INTO pessoas (nome, sobrenome, cpf, telefone, endereco)
VALUES ('Bruno', 'Oliveira', '987.654.321-00', '(61) 99876-5432', 'Av. Central, 456');

INSERT INTO pessoas (nome, sobrenome, cpf, telefone, endereco)
VALUES ('Carla', 'Souza', '111.222.333-44', '(61) 93456-7890', 'Travessa do Sol, 789');

SELECT * FROM pessoas;
```
Código executado.

![alt text](<Captura de tela 2025-10-08 144336.png>)

O banco está funcionando e pronto para receber consultas, inserções e modificações.

### Persistência de dados.

Da maneira como foi criado o container, caso este seja parado e novamente iniciado, os dados do banco se mantém.

Porém, caso o container seja removido, seus dados serão perdidos. Para evitar isso podemos utilizar o recurso de `volumes` para que os dados do container sejam salvos separadamente, e assim, permaneçam mesmo apos a remoção do container.

Removendo o container atual.
```bash
docker ps -a

docker stop fc98b45b7fbc

docker rm fc98b45b7fbc

docker ps -a
```
![alt text](<Captura de tela 2025-10-08 145933.png>)

Paramos o container em execução e o removemos.

Vamos recriar o container com as opções desejadas.

```bash
docker run -dit --name meu_banco -p 5432:5432 -e POSTGRES_PASSWORD=aluno -v pgdata:/var/lib/postgresql/data postgres

```
![alt text](<Captura de tela 2025-10-08 150947.png>)

Recriamos o container com as mesmas opções anteriores, adicionando o mapeamento de volume para persistência dos dados.

A opção `-v pgdata:/var/lib/postgresql/data` cria um volume chamado `pgdata` onde serão salvos os dados dos serviços do container.

É possível visualizar e manipular os volumes com os comandos:

| Comando                                      | Descrição                                                  |
|---------------------------------------------|------------------------------------------------------------|
| `docker volume ls`                          | Lista todos os volumes existentes                          |
| `docker volume inspect nome_do_volume`      | Mostra detalhes de um volume específico                    |
| `docker volume create nome_do_volume`       | Cria um novo volume manualmente                            |
| `docker volume rm nome_do_volume`           | Remove um volume (se não estiver em uso)                   |
| `docker volume prune`                       | Remove todos os volumes não utilizados                     |
| `-v nome:/caminho` no `docker run`          | Mapeia volume ao iniciar um container                      |
| `docker volume ls`                          | Verifica se o volume foi criado com sucesso                |
| `docker volume inspect pgdata`             | Inspeciona o volume `pgdata` usado para persistência       |

![alt text](<Captura de tela 2025-10-08 151731.png>)

Verificamos containers e os volumes.

**Inserindo dados no banco**

Vamos inserir os mesmos dados utilizados anteriormente. Basta conectar o pgAdmin4 no banco e executar os mesmos comandos de antes.

![alt text](<Captura de tela 2025-10-08 144336-1.png>)

**Testando a persistência**

Com o banco criado e populado, agora vamos remover o container e criar outro, apontando para o mesmo volume.

Removendo container atual.
```bash
docker ps -a

docker stop meu_banco

docker rm meu_banco

docker ps -a
```
![alt text](<Captura de tela 2025-10-08 152327.png>)

Container removido.

Mesmo após a remoção do container, o volume antes vinculado a ele, ainda permanece.

![alt text](<Captura de tela 2025-10-08 152610.png>)

Na saída podemos ver que o volume `pgdata` ainda existe. Assim quando um novo container for criado, pode ser vinculado a este volume e aproveitar os dados nele inseridos anteriormente.

Criando um novo container e utilizando o volume existente.

```bash
docker run -dit --name meu_banco2 -p 5432:5432 -e POSTGRES_PASSWORD=aluno -v pgdata:/var/lib/postgresql/data postgres

docker ps
```
![alt text](<Captura de tela 2025-10-08 152932.png>)

Criamos um novo container com um nome diferente e apontando para o mesmo volume de antes.

Ao acessar o pgAdmin, podemos ver que a estrutura do banco permanece a mesma.

![alt text](<Captura de tela 2025-10-08 153250.png>)

Ao realizar uma consulta na base, podemos ver que os dados inseridos no container que foi removido, ainda permanecem no banco.

Neste experimento, demonstramos como é rápido e prático configurar um ambiente de banco de dados utilizando Docker. Além da agilidade na execução, observamos que é possível garantir a persistência dos dados mesmo após a remoção do container, graças ao uso de volumes. Essa abordagem permite reuso eficiente das informações e facilita a manutenção do ambiente em diferentes ciclos de desenvolvimento.