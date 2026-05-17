print("Estou aqui")


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    ...
    'meu_app',
]


from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('blog/', include('blog.urls')),
]


from django.http import HttpResponse

def minha_view(request):
    return HttpResponse("Olá, mundo!")



from django.http import JsonResponse

def dados_api(request):
    return JsonResponse({'status': 'ok', 'mensagem': 'API funcionando'})


from django.shortcuts import render

def pagina_inicial(request):
    return render(request, 'index.html')


meuprojeto/
├── blog/
│   ├── templates/
│   │   └── blog/
│   │       └── post_list.html



TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        ...
    },
]

<h1>Lista de Posts</h1>

<ul>
  {% for post in posts %}
    {% if post.publicado %}
      <li>
        <strong>{{ post.titulo }}</strong><br>
        {{ post.conteudo }}<br>
        Publicado em: {{ post.data_publicacao }}
      </li>
    {% else %}
      <li><em>{{ post.titulo }} (rascunho)</em></li>
    {% endif %}
  {% empty %}
    <li>Nenhum post disponível.</li>
  {% endfor %}
</ul>


from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('blog/', include('blog.urls')),  # Inclui as URLs do app 'blog'
]


from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('<int:id>/', views.post_detail, name='post_detail'),
]

SELECT * FROM posts WHERE publicado = TRUE;


Post.objects.filter(publicado=True)



from django.db import models

class Post(models.Model):
    titulo = models.CharField(max_length=100)
    conteudo = models.TextField()
    data_publicacao = models.DateTimeField(auto_now_add=True)
    publicado = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo
    

python manage.py makemigrations
python manage.py migrate

posts = Post.objects.filter(publicado=True)


from django.db import models

class Comentario(models.Model):
    autor = models.CharField(max_length=100)
    texto = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.autor}: {self.texto[:30]}"
    


    from django.shortcuts import render, redirect
from .models import Comentario

def salvar_comentario(request):
    if request.method == 'POST':
        autor = request.POST.get('autor')
        texto = request.POST.get('texto')

        novo_comentario = Comentario(autor=autor, texto=texto)
        novo_comentario.save()  # Salva no banco de dados

        return redirect('comentarios')  # Redireciona para a página de comentários

    return render(request, 'formulario.html')


python3 --version
apt install python3.12-venv
python3 -m venv meuAmbiente
source meuAmbiente/bin/activate


class Comentario(models.Model):
    autor = models.CharField(max_length=100)
    texto = models.TextField()


from rest_framework import viewsets
from .models import Comentario
from .serializers import ComentarioSerializer

class ComentarioViewSet(viewsets.ModelViewSet):
    queryset = Comentario.objects.all()
    serializer_class = ComentarioSerializer


from rest_framework.permissions import IsAuthenticatedOrReadOnly

class ComentarioViewSet(viewsets.ModelViewSet):
    ...
    permission_classes = [IsAuthenticatedOrReadOnly]


from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ComentarioViewSet

router = DefaultRouter()
router.register(r'comentarios', ComentarioViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

from rest_framework import viewsets
from .models import Comentario
from .serializers import ComentarioSerializer

class ComentarioViewSet(viewsets.ModelViewSet):
    queryset = Comentario.objects.all()
    serializer_class = ComentarioSerializer
    http_method_names = ['get']


from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Comentario
from .serializers import ComentarioSerializer

@api_view(['GET'])
def comentarios_api(request):
    comentarios = Comentario.objects.all()
    serializer = ComentarioSerializer(comentarios, many=True)
    return Response(serializer.data)
