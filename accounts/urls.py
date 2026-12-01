from django.urls import path
from accounts import views

urlpatterns = [

    path("accounts/signup", views.AccountCreateView.as_view(), name="signup"),
    # tela de usuários, só o admin acessa
    path("usuarios/", views.UsuarioListView.as_view(), name="lista_usuarios"),
    path("usuarios/<int:pk>/editar/", views.UsuarioUpdateView.as_view(), name="editar_usuario"),
    
]