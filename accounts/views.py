from django.views.generic.edit import CreateView, UpdateView
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.contrib.auth.hashers import make_password
from django.contrib import messages
from django.contrib.auth import get_user_model
from accounts.forms import AccountSignupForm


User = get_user_model()


# view de cadastro (signup) do usuário, usando CreateView
class AccountCreateView(CreateView):
    model = User
    template_name = "registration/cadastro.html"
    form_class = AccountSignupForm
    success_url = reverse_lazy('login')
    success_message = "Usuário criado com sucesso"

    # antes de salvar, criptografa a senha digitada (senão salvaria como texto puro)
    def form_valid(self, form):
        form.instance.password = make_password(form.instance.password)
        form.save()
        messages.success(self.request, self.success_message)
        return super().form_valid(form)


# lista de usuários, só o admin acessa
class UsuarioListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = User
    template_name = "accounts/usuario_lista.html"
    context_object_name = "usuarios"

    def test_func(self):
        # só o admin pode ver a lista de usuários
        return self.request.user.eh_admin

    def get_queryset(self):
        # começo com todos os usuários, em ordem alfabética
        usuarios = User.objects.all().order_by("username")

        busca = self.request.GET.get("busca")
        nivel = self.request.GET.get("nivel")
        ativo = self.request.GET.get("ativo")

        # só filtro se a pessoa preencheu
        if busca:
            usuarios = usuarios.filter(username__icontains=busca)
        if nivel:
            usuarios = usuarios.filter(nivel=nivel)
        if ativo == "1":
            usuarios = usuarios.filter(is_active=True)
        if ativo == "0":
            usuarios = usuarios.filter(is_active=False)

        return usuarios


# edição do usuário, o admin muda o nível e se está ativo
class UsuarioUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = User
    # aqui o admin só mexe no nível e se o usuário está ativo
    fields = ["nivel", "is_active"]
    template_name = "accounts/usuario_form.html"
    success_url = reverse_lazy("lista_usuarios")

    def test_func(self):
        return self.request.user.eh_admin

    def form_valid(self, form):
        messages.success(self.request, "Usuário atualizado com sucesso!")
        return super().form_valid(form)