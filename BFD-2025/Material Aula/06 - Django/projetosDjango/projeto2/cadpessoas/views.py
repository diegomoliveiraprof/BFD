from rest_framework import viewsets
from .models import Pessoas
from .serializres import PessoasSerializer

# Create your views here.
class PessoasViewSet(viewsets.ModelViewSet):
   queryset = Pessoas.objects.all().order_by('id')
   serializer_class = PessoasSerializer
   http_method_names = ['get']