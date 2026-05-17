


docker --version           # Ver versão instalada
docker info                # Informações do sistema Docker
docker ps                  # Lista containers em execução
docker ps -a               # Lista todos containers (inclusive parados)


docker pull nginx          # Baixa imagem do Nginx
docker images              # Lista imagens disponíveis localmente
docker rmi <imagem>        # Remove imagem
docker build -t minha-imagem .   # Cria imagem a partir de Dockerfile


docker run hello-world     # Executa container de teste
docker run -it ubuntu bash # Executa Ubuntu com terminal interativo
docker start <id/nome>     # Inicia container parado
docker stop <id/nome>      # Para container em execução
docker rm <id/nome>        # Remove container

#Volumes
docker volume create meu-volume         # Cria volume
docker run -v meu-volume:/dados ...     # Usa volume no container
docker volume ls                        # Lista volumes existentes
docker volume inspect meu-volume        # Mostra detalhes do volume
docker volume rm meu-volume             # Remove volume (se não estiver em uso)

#Bind Mouts
docker run -v /caminho/do/host:/caminho/do/container imagem #Montar uma pasta do container na maquina hospedeira


#visualizar logs
docker logs id_container    #logs do container

#visualuzar informações de elementos [volume | image | network]
docker inspect elemento

docker network ls #Ver redes existentes
docker network ls


📄 Inspecionar uma rede
docker network inspect nome-da-rede


🛠️ Criar uma rede personalizada
docker network create minha-rede


🚀 Executar container em uma rede específica
docker run -d --name meu-container --network minha-rede nginx


🔗 Conectar container a uma rede existente
docker network connect minha-rede outro-container


❌ Desconectar container de uma rede
docker network disconnect minha-rede meu-container


🧹 Remover rede (sem containers conectados)
docker network rm minha-rede






docker network ls #Ver redes existentes
docker network inspect nome-da-rede #Inspecionar uma rede
docker network create minha-rede #Criar uma rede personalizada
docker run -d --name meu-container --network minha-rede nginx #Executar container em uma rede específica
docker network connect minha-rede outro-container #Conectar container a uma rede existente
docker network disconnect minha-rede meu-container #Desconectar container de uma rede
docker network rm minha-rede #Remover rede (sem containers conectados)

#Driver de rede
docker network create --driver bridge minha-rede
docker network create --driver host rede-host
docker network create --driver overlay rede-overlay


docker run -p 80:80 apache


docker run -d -v 'C:\Users\Diego\Desktop\':/usr/local/apache2/htdocs/ --name meu_webserber  httpd:2.4


docker run -d -v /c/Users/Diego/Desktop/httpd:/usr/local/apache2/htdocs/ --name meu_webserver httpd:2.4

python manage.py makemigrations #prepara para criação das tabelas (não cria)
python manage.py migrate        #cria as tabelas


posts = Post.objects.filter(publicado=True)




pip3 install django


django-admin startproject projeto1 .
python3 manage.py startapp comentarios



python manage.py makemigrations
python manage.py migrate
python manage.py runserver


source meuAmbiente/bin/activate

pip install djangorestframework


curl -X POST localhost:8000/comentarios/ -H "Content-Type: application/json" -d '{"autor": "aluno4", "texto": "teste via cli"}'
curl --head  localhost:8000/comentarios/


python3 manage.py makemigrations cadpessoas

python3 manage.py migrate

python manage.py shell < importaDados.py

python manage.py shell

from cadpessoas.models import Pessoa
Pessoa.objects.count()
Pessoa.objects.first()



pip install drf-spectacular[swagger-ui]

pip install drf-spectacular[sidecar]