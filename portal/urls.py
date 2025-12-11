from django.contrib import admin
from django.urls import path
from .views import Home, ListarAtividades, Concluir, CadastrarUsuario

urlpatterns = [
    path('',Home, name="home"),
    path("Cadastrar", CadastrarUsuario, name="cadastrar"),
    path('Atividades', ListarAtividades, name="atividades"),
    #path('Concluir/<int:id>', Concluir, name="concluir"),
]
