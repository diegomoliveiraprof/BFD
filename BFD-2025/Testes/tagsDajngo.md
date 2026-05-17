### Tabela de Tags de Template do Django

| **Tag**               | **Categoria**         | **Descrição**                                                                 |
|-----------------------|------------------------|--------------------------------------------------------------------------------|
| `{% for %}`           | Controle de fluxo      | Itera sobre uma lista de objetos.                                              |
| `{% empty %}`         | Controle de fluxo      | Exibe conteúdo alternativo se a lista estiver vazia dentro de um `{% for %}`. |
| `{% if %}`            | Controle de fluxo      | Executa um bloco condicional.                                                  |
| `{% elif %}` / `{% else %}` | Controle de fluxo | Blocos adicionais para condições alternativas.                                |
| `{% block %}`         | Estrutura/layout       | Define uma área que pode ser sobrescrita em templates filhos.                 |
| `{% extends %}`       | Herança de template    | Indica que o template herda de outro.                                          |
| `{% include %}`       | Inclusão de template   | Insere outro template dentro do atual.                                         |
| `{% load %}`          | Utilitária             | Carrega filtros ou tags personalizadas.                                        |
| `{% csrf_token %}`    | Segurança              | Gera um token de proteção para formulários POST.                              |
| `{% static %}`        | Arquivos estáticos     | Referencia arquivos estáticos como CSS, JS e imagens.                         |
| `{% url %}`           | Navegação              | Gera URLs com base no nome da view.                                            |
| `{% comment %}`       | Comentário             | Ignora conteúdo dentro do bloco no render HTML.                               |




### Tipos de Campos em Models do Django

| **Campo**             | **Descrição**                                |
|-----------------------|----------------------------------------------|
| `CharField`           | Texto curto com limite de caracteres         |
| `TextField`           | Texto longo                                  |
| `IntegerField`        | Número inteiro                               |
| `BooleanField`        | Verdadeiro ou falso                          |
| `DateTimeField`       | Data e hora                                  |
| `EmailField`          | Validação de e-mail                          |
| `DecimalField`        | Número decimal com precisão definida         |
| `FloatField`          | Número decimal de ponto flutuante            |
| `ForeignKey`          | Relacionamento com outro model (1:N)         |
| `ManyToManyField`     | Relacionamento entre muitos para muitos (N:N)|
| `OneToOneField`       | Relacionamento de um para um (1:1)           |
| `FileField`           | Upload de arquivos                           |
| `ImageField`          | Upload de imagens                            |