# Prática 2 - WebServer Docker.

## Objetivos

- Configuração de um container com servidor web
  - Executar o container e testar o acesso ao serviço via navegador.
  - Personalizar os arquivos de configuração do serviço.
  - Demonstrar o uso de bind mount para mapear pastas da máquina hospedeira para o container.

## Prática

### Verificando o ambiente

Verificar se o docker está ativo e se existem containers rodando.
```bash
docker ps -a     # todos os contêineres (inclusive parados)
```
Saída:
![alt text](<Captura de tela 2025-10-07 081720.png>)

Verificar as imagens disponíveis localmente.
```bash
docker images    # lista as imagens locais
```
![alt text](<Captura de tela 2025-10-07 081804.png>)

### Baixando imagem
Vamos baixar do docker hub, uma imagem de um servidor web, neste caso o Apache. Ao realizar a busca no site do docker hub é possível identificar que a imagem se chama `httpd:2.4`.
```bash
docker pull httpd:2.4  # download da imagem httpd na versão 2.4

docker images
```
![alt text](<Captura de tela 2025-10-07 081929.png>)

Após o download da imagem é possível visualizar que ela se encontra disponível localmente. Agora podemos criar um container com ela.

## Configurando 
**Executando o container**

Vamos executar o container com algumas opções.

```bash
docker run -dit --name meu_webserver -p 8080:80 httpd:2.4

docker ps
```
![alt text](<Captura de tela 2025-10-07 082906.png>)

Na saída podemos verificar que:

- Criamos um container da imagem httpd, na versão 2.4;
- Fornecemos um nome personalizado com a opção `--name`;
- Mapeamos a porta 80 interna (container) para a porta 8080 externa (hospedeiro), para tornar o serviço acessível externamente;
- Verificamos que o container está executando.

**Testando**

Como se trata de um serviço web, podemos testar o acesso usando o navegador.

```bash
localhost:8080
```
![alt text](<Captura de tela 2025-10-07 083533.png>)

Como a porta interna do serviço foi mapeada para a porta externa do hospedeiro `-p 8080:80`, o acesso serviço é feito usando o endereço local do hospedeiro, seguido do numero da porta externa do serviço `localhost:8080`.

Neste ponto, podemos ver a página de testes do servidor web.

**Editando arquivos no servidor**

Para personalizar a página no servidor, é necessário editar arquivos para dentro do container.

Isso pode ser feito de dois modos, acessando diretamente o terminal do SO do container e editando os arquivos, ou mapeando a pasta interna do serviço (container) para uma pasta externa na maquina hospedeira onde se pode editar o conteúdo.

Vamos testar as duas formas.

**Editando arquivos diretamente no container**

*Obs.: esse modo vai requerer um pouco de conhecimento de CLI Linux, posteriormente faremos de um modo mais "fácil"*

Para editar os arquivos do serviço é necessário saber qual a pasta/diretório de trabalho "Workdir" onde ficam os arquivos de configuração do serviço.

Essa informação pode ser encontrada na documentação da imagem no Docker Hub ou usando o comando `inspect` para verificar os detalhes da imagem.

```bash
docker images

docker inspect ca375ab8ef2c
```
Saída

![alt text](<Captura de tela 2025-10-07 085942.png>)

Nas informações de saída vamos procurar pela chave `WorkingDir`.

![alt text](<Captura de tela 2025-10-07 090132.png>)

Neste caso, podemos verificar que o caminho é `/usr/local/apache2/`, nesta pasta encontraremos os arquivos do serviço.

Acessando a CLI do SO do container.

```bash
docker exec -it meu_webserver /bin/bash
```
![alt text](<Captura de tela 2025-10-07 084938.png>)

Na saída podemos ver que o terminal do hospedeiro mudou para a CLI do container.

Navegamos até a pasta de configurações do serviço.

```bash
cd /usr/local/apache2    # acessar a pasta desejada

ls -l                    # listar conteúdo da pasta
```
![alt text](<Captura de tela 2025-10-07 090725.png>)

Na saída podemos verificar que:
- Entramos na pasta de configurações do serviço;
- Listamos o conteúdo da pasta.

É possível verificar que existem diversas sub-pastas, e cada uma tem sua função na configuração do serviço. Neste caso queremos editar os arquivos `.html`, que são exibidos pelo serviço, nesta imagem docker eles estão na pasta `htdocs`. 

Vamos acessar a pasta e verificar os arquivos.
```bash
ls

cd htdocs   

ls                    
```
![alt text](<Captura de tela 2025-10-07 091426.png>)

Podemos verifica que dentro da pasta existe apenas um arquivo, chamado `index.html`, é ele que vamos editar.


Editando arquivos.

```bash
apt update

apt install nano 

nano index.html


```
Neste container não haviam editores de texto instalados, existem outros meios de editar um arquivo sem editor de texto. Mas optamos por instalar um editor chamado `nano`, ainda existem outros editores que podem ser instalados.

Após a instalação podemos editar o arquivo com o comando: `nano index.html`

![alt text](<Captura de tela 2025-10-07 095417.png>)

Apagamos o conteúdo original e colocamos o nosso personalizado:

```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <title>Minha Primeira Pagina</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background-color: #f2f2f2;
      text-align: center;
      padding: 50px;
    }
    h1 {
      color: #333;
    }
    p {
      color: #666;
    }
  </style>
</head>
<body>
  <h1>Ola, mundo!</h1>
  <p>Essa eh a minha primeira pagina HTML.</p>
  <p> Editado de dentro do container!!</p>
  <a href="https://nead.ifb.edu.br">Visite nosso NEAD</a>
</body>
```
Basta salvar e sair do editor, neste caso `control + o `  depois  `enter` para salvar , e `control + x` para sair.

**Testando**

Feita a edição e com o arquivo salvo, basta voltar ao navegador e atualizar para visualizar as modificações.

![alt text](<Captura de tela 2025-10-07 095103.png>)

**Mapeamento com bind mount. Edição direto na máquina hospedeira**

Uma alternativa ao processo de acessar a CLI do container e editar os arquivos diretamente, é mapear uma pasta interna no container para uma pasta externa no hospedeiro, usando `bind mount`.

Caso o container esteja em execução, é necessário parar e apagar ele para recriar com as opções desejadas.
```bash
docker ps -a

docker stop 7a4ad0c9f590

docker rm 7a4ad0c9f590

docker ps -a
```
![alt text](<Captura de tela 2025-10-07 142749.png>)
Na saída podemos ver que:

- Listamos os containers;
- Paramos o container pelo seu ID;
- Removemos o container pelo seu ID;
- Verificamos que realmente foi apagado.
- **_Obs.: neste processo todo os dados do container são perdidos_**

Para realizar o mapeamento de pastas, criamos uma pasta no hospedeiro e na execução do novo container, apontamos para a pasta dentro do container.

Criamos uma pasta algum ponto do sistema do hospedeiro

![alt text](<Captura de tela 2025-10-07 143938.png>)

Executamos o container com as opções de mapeamento.

```bash
docker run -dit --name meu_webserver -p 8080:80 -v C:/Docker/paginas_webserver:/usr/local/apache2/htdocs/ httpd:2.4
# o coídgo é em uma linha só

docker ps
```
![alt text](<Captura de tela 2025-10-07 144533.png>)

Agora o container está executando com o mapeamento da pasta externa `C:/Docker/paginas_webserver` para a interna `/usr/local/apache2/htdocs/`.

Tudo que for criado ou editado na pasta externa irá refletir na pasta interna.

Vamos criar um arquivo `index.html` na pasta externa e testar.

Neste caso criamos e editamos o arquivo pela interface gráfica do Windows.
![alt text](<Captura de tela 2025-10-07 145301.png>)

Copiamos o código usado anteriormente para o novo arquivo, salvamos e podemos testar no navegador.

![alt text](<Captura de tela 2025-10-07 145315.png>)

Feito, agora podemos editar os arquivos na máquina hospedeira que isso irá se refletir no container.

Adicionalmente, se o container for removido, a pasta na maquina hospedeira permanece, e se um novo container for criado, pode apontar novamente para esta pasta e funcionar com os arquivos já editados.

