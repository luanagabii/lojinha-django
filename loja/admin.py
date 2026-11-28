from django.contrib import admin
from .models import AssinanteNewsletter, MensagemContato, Produto


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'linha', 'ano', 'preco', 'geracao', 'estado', 'somente_cofre')
    list_filter = ('somente_cofre',)


@admin.register(MensagemContato)
class MensagemContatoAdmin(admin.ModelAdmin):
    list_display = ('assunto', 'nome', 'email', 'criada_em')
    list_filter = ('assunto', 'criada_em')
    search_fields = ('nome', 'email', 'mensagem')
    readonly_fields = ('criada_em',)


@admin.register(AssinanteNewsletter)
class AssinanteNewsletterAdmin(admin.ModelAdmin):
    list_display = ('email', 'criada_em')
    search_fields = ('email',)
    readonly_fields = ('criada_em',)