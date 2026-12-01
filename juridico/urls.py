from django.urls import path
from . import views

urlpatterns = [
    path("", views.ClienteListView.as_view(), name="home"),

    # Clientes
    path("clientes/", views.ClienteListView.as_view(), name="clientes"),
    path("clientes/novo/", views.ClienteCreateView.as_view(), name="cadastrar_cliente"),
    path("clientes/<int:pk>/detalhe/", views.ClienteDetailView.as_view(), name="detalhe_cliente"),
    path("clientes/<int:pk>/editar/", views.ClienteUpdateView.as_view(), name="editar_cliente"),
    path("clientes/<int:pk>/excluir/", views.ClienteDeleteView.as_view(), name="excluir_cliente"),

    # Tipos de processo
    path("tipos/", views.TipoProcessoListView.as_view(), name="listar_tipos"),
    path("tipos/novo/", views.TipoProcessoCreateView.as_view(), name="cadastrar_tipo"),
    path("tipos/<int:pk>/editar/", views.TipoProcessoUpdateView.as_view(), name="editar_tipo"),
    path("tipos/<int:pk>/excluir/", views.TipoProcessoDeleteView.as_view(), name="excluir_tipo"),

    # Processos
    path("processos/", views.ProcessoListView.as_view(), name="listar_processos"),
    path("processos/novo/", views.ProcessoCreateView.as_view(), name="cadastrar_processo"),
    path("processos/<int:pk>/editar/", views.ProcessoUpdateView.as_view(), name="editar_processo"),
    path("processos/<int:pk>/excluir/", views.ProcessoDeleteView.as_view(), name="excluir_processo"),
    path("processos/<int:pk>/detalhe/", views.ProcessoDetailView.as_view(), name="detalhe_processo"),

    # sentença
    path("processos/<int:pk>/sentenca/nova/", views.SentencaCreateView.as_view(), name="cadastrar_sentenca"),
    path("sentencas/<int:pk>/editar/", views.SentencaUpdateView.as_view(), name="editar_sentenca"),
    path("sentencas/<int:pk>/excluir/", views.SentencaDeleteView.as_view(), name="excluir_sentenca"),

    # Prazos
    path("prazos/", views.PrazoListView.as_view(), name="listar_prazos"),
    path("prazos/novo/", views.PrazoCreateView.as_view(), name="cadastrar_prazo"),
    path("prazos/<int:pk>/editar/", views.PrazoUpdateView.as_view(), name="editar_prazo"),
    path("prazos/<int:pk>/excluir/", views.PrazoDeleteView.as_view(), name="excluir_prazo"),

    # Andamentos
    path("andamentos/", views.AndamentoListView.as_view(), name="listar_andamentos"),
    path("andamentos/novo/", views.AndamentoCreateView.as_view(), name="cadastrar_andamento"),
    path("andamentos/<int:pk>/editar/", views.AndamentoUpdateView.as_view(), name="editar_andamento"),
    path("andamentos/<int:pk>/excluir/", views.AndamentoDeleteView.as_view(), name="excluir_andamento"),


]