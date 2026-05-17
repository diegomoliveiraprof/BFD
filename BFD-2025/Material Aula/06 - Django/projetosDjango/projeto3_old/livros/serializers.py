from rest_framework import serializers  # ferramentas do DRF para (de)serialização
from .models import Autor, Livro       # importa os modelos usados nos serializers

# Serializer para o modelo Autor — converte Autor <-> JSON automaticamente
class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor                 # modelo alvo
        fields = ['id', 'nome']       # campos expostos/aceitos pelo serializer

# Serializer para o modelo Livro — inclui o autor aninhado
class LivroSerializer(serializers.ModelSerializer):
    autor = AutorSerializer()        # representa o autor usando AutorSerializer (aninhado)

    class Meta:
        model = Livro                
        fields = '__all__'           

    # Sobrescreve a criação para tratar o autor aninhado:
    # - recebe dados validados com 'autor' como dict
    # - busca ou cria o Autor correspondente pelo nome
    # - cria o Livro referenciando o Autor encontrado/criado
    def create(self, validated_data):
        autor_data = validated_data.pop('autor')                    # extrai dados do autor
        autor, _ = Autor.objects.get_or_create(nome=autor_data['nome'])  # obtém ou cria Autor
        livro = Livro.objects.create(autor=autor, **validated_data)      # cria o Livro com o autor
        return livro