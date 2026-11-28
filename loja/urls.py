# Aqui ligamos cada endereço (URL) a uma view.
from django.urls import path 
from . import views 
app_name = "loja" 

urlpatterns = [

path("", views.index, name="index"),

path("produto/<int:produto_id>/", views.produto, name="produto"),

path("carrinho/", views.carrinho, name="carrinho"),

path("obrigado/", views.obrigado, name="obrigado"),

path("obrigado-email/", views.obrigadoemail, name="obrigadoemail"),

path("cofre/", views.cofre, name="cofre"),

path("contato/", views.contato, name="contato"),

path("adicionar/<int:produto_id>/", views.adicionar, name="adicionar"),

path("remover/<int:produto_id>/", views.remover, name="remover"),

path("finalizar/", views.finalizar, name="finalizar"),
]
