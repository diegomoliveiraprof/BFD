# Prática 1 - Comandos básicos Docker.

## Objetivos
- Prática com comandos básicos do Docker
  - Manipular imagens e containers (criar, listar, remover).
  - Visualizar informações detalhadas de imagens e containers.
  - Configurar containers com opções de rede, porta e mapeamento de diretórios.
  - Acessar o sistema operacional do container e interagir com seus arquivos.

## Prática

### Verificando o ambiente

Verificar se o docker está ativo e se existem containers rodando.
```bash
docker ps -a     # todos os contêineres (inclusive parados)
```
Saída:
![alt text](<Captura de tela 2025-10-06 182112.png>)

A saída demonstra que não existem containers parados nem rodando na máquina.

Verificar as imagens disponíveis localmente.
```bash
docker images    # lista as imagens locais
```
![alt text](<Captura de tela 2025-10-06 182455.png>)

A saída demonstra que não existem imagens disponíveis localmente.

### Baixando imagem
Vamos baixar do docker hub, uma imagem de um servidor web, neste caso o Apache. Ao realizar a busca no site do docker hub é possível identificar que a imagem se chama `httpd:2.4`.
```bash
docker pull httpd:2.4  # download da imagem httpd na versão 2.4

docker images
```
![alt text](<Captura de tela 2025-10-06 183102.png>)

Após o download da imagem é possível visualizar que ela se encontra disponível localmente. Agora podemos criar um container com ela.

## Testando 
Vamos criar um container de teste.

**Criando um container**

```bash
docker run -d httpd:2.4  # cria e executa o container

docker ps 
```
![alt text](<Captura de tela 2025-10-06 184307.png>)

Este é o comando básico para executar um container. Na saída é possível ver que o container está em execução. 

Na coluna `CONTAINER ID` vemos o ID do container, vamos utilizar essa informação para manipular este container.

Na coluna `NAMES`, vemos que como um nome personalizado não foi informado na criação, ele recebe um nome aleatório. 

Na coluna `PORTS` é possível ver que o serviço está na porta 80  interna (container), mas como ela não foi mapeada para uma porta externa (do hospedeiro), não será possível acessar o serviço.

**Acessando o terminal do container**

Vamos acessar o terminal do container para ter acesso aos seus arquivos.

```bash
docker exec -it 9d92ffade80b /bin/bash  # acesso ao CLI do container
```
![alt text](<Captura de tela 2025-10-06 190449.png>)

Na saída é possível ver que terminal do Windows (hospedeiro) muda para CLI Linux do SO do container. Neste ponto é possível interagir com os arquivos e as configurações do SO e dos serviços do container. Para sair, basta digitar `exit` e o terminal volta para o hospedeiro.

**Parando um container**

É possível parar um container em execução.
```bash
docker ps
docker stop 9d92ffade80b
docker ps
```
![alt text](<Captura de tela 2025-10-06 191106.png>)

Na saída, verificamos os containers em execução, em seguida paramos o container usando o ID dele, e verificamos novamente os containers em execução, neste caso não temos mais nem um executando.

**Iniciando um container parado**

Podemos iniciar novamente um container que está parado.

```bash
docker ps -a
docker start 9d92ffade80b
docker ps
```
![alt text](<Captura de tela 2025-10-06 192523.png>)
Na saída é possível ver que: 
- Verificamos todos os containers, inclusive os parados. 
- Iniciamos o container parado.
- Verificamos novamente para ver que o `STATUS` do container mudou.

**Removendo um container**

Caso necessário é possível remover um container que não queremos mais ou que precisamos recriar. 

```bash
docker ps -a
docker stop 9d92ffade80b
docker ps -a
docker rm 9d92ffade80b
docker ps -a
```
![alt text](<Captura de tela 2025-10-06 193159.png>)

Para remover um container é necessário que este esteja parado.

Na saída podemos verificar que:
- Verificamos que o container está com `STATUS Up`.
- Paramos o container.
- Verificamos que o `STATUS Exited`.
- Removemos o container pelo seu ID.
- Verificamos novamente para certificar que foi removido.

**Removendo imagens**

Caso não vá mais utilizar uma determinada imagem, é possível remover a imagem.

```bash
docker images
docker rmi ca375ab8ef2c
docker images
```

![alt text](<Captura de tela 2025-10-06 194016.png>)

Para remover uma imagem é necessário que ela não esteja ligada a nem um container, em execução ou parado.

Na saída podemos verificar que:
- Verificamos as imagens disponíveis localmente.
- Removemos a imagem pelo seu ID.
- Verificamos novamente para certificar que foi removida.
  


Nesta atividade prática, exploramos os principais comandos de manipulação de imagens e contêineres Docker, incluindo o download, criação, execução, interrupção e remoção. Também acessamos a interface de linha de comando (CLI) interna dos contêineres para interagir diretamente com o sistema operacional e verificamos o status e as propriedades de cada instância em execução ou parada.
