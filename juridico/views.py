# imports que o arquivo já tinha
from django.shortcuts import get_object_or_404
from django.contrib import messages
from juridico.models import Cliente, TipoProcesso, Processo, Prazo, Andamento, Sentenca
from juridico.forms import ClienteForm, TipoProcessoForm, ProcessoForm, PrazoForm, AndamentoForm, SentencaForm
from datetime import timedelta


# imports novos pras views em classe
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.http import HttpResponseRedirect
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    ListView, CreateView, UpdateView, DeleteView, DetailView,
)




class ClienteListView(LoginRequiredMixin, ListView):
    # o ListView serve pra listar, ele busca os registros e manda pro html
    model = Cliente
    template_name = "juridico/clientes.html"
    context_object_name = "clientes"

    def get_queryset(self):
        # começo só com os clientes ativos, por causa do meu soft delete
        clientes = Cliente.objects.filter(ativo=True)

        # pego o que veio na URL, tipo /clientes/?nome=ana
        nome = self.request.GET.get("nome")
        email = self.request.GET.get("email")

        # só filtro se a pessoa digitou alguma coisa
        if nome:
            clientes = clientes.filter(nome__icontains=nome)
        if email:
            clientes = clientes.filter(email__icontains=email)

        return clientes


class ClienteDetailView(LoginRequiredMixin, DetailView):
    # o DetailView mostra um cliente só, a tela de detalhes
    model = Cliente
    template_name = "juridico/cliente_detail.html"
    context_object_name = "cliente"

    def get_queryset(self):
        # só abre cliente ativo
        return Cliente.objects.filter(ativo=True)

    def get_context_data(self, **kwargs):
        # pego o que o já manda pro html e acrescento os processos do cliente
        context = super().get_context_data(**kwargs)
        # self.object é o cliente que está aberto, esse é o meu 1:N na tela
        context["processos"] = Processo.objects.filter(cliente=self.object, ativo=True)
        return context


class ClienteCreateView(LoginRequiredMixin, CreateView):
    # o CreateView mostra o formulário vazio e salva quando eu clico em salvar
    model = Cliente
    form_class = ClienteForm
    template_name = "juridico/cliente_form.html"
    # depois de salvar volta pra lista
    success_url = reverse_lazy("clientes")
    # mando o título pro html
    extra_context = {"titulo": "Cadastrar Cliente"}

    def form_valid(self, form):
        # só cai aqui se o formulário estiver válido
        messages.success(self.request, "Cliente cadastrado com sucesso!")
        return super().form_valid(form)


class ClienteUpdateView(LoginRequiredMixin, UpdateView):
    # o UpdateView acha o cliente pelo pk da URL e já preenche o formulário
    model = Cliente
    form_class = ClienteForm
    template_name = "juridico/cliente_form.html"
    success_url = reverse_lazy("clientes")
    extra_context = {"titulo": "Editar Cliente"}

    def get_queryset(self):
        return Cliente.objects.filter(ativo=True)

    def form_valid(self, form):
        messages.success(self.request, "Cliente atualizado com sucesso!")
        return super().form_valid(form)


class ClienteDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    # o DeleteView mostra a tela de "tem certeza que quer excluir?"
    model = Cliente
    template_name = "juridico/cliente_delete.html"
    success_url = reverse_lazy("clientes")

    def get_queryset(self):
        return Cliente.objects.filter(ativo=True)

    def form_valid(self, form):
        # esse é o soft delete: não apago do banco, só marco como inativo
        self.object.ativo = False
        self.object.save()
        messages.success(self.request, "Cliente excluído com sucesso!")
        return HttpResponseRedirect(self.get_success_url())

    def test_func(self):
        # só deixo entrar quem é admin, o user comum recebe erro 403
        return self.request.user.eh_admin


class TipoProcessoListView(LoginRequiredMixin, ListView):
    model = TipoProcesso
    template_name = "juridico/tipos_processo.html"
    # confere no for do html qual nome ele usa
    context_object_name = "tipos"

    def get_queryset(self):
        # começo só com os tipos ativos, por causa do meu soft delete
        tipos = TipoProcesso.objects.filter(ativo=True)

        nome = self.request.GET.get("nome")

        # só filtro se a pessoa digitou alguma coisa
        if nome:
            tipos = tipos.filter(nome__icontains=nome)

        return tipos


class TipoProcessoCreateView(LoginRequiredMixin, CreateView):
    model = TipoProcesso
    form_class = TipoProcessoForm
    template_name = "juridico/tipo_processo_form.html"
    success_url = reverse_lazy("listar_tipos")
    extra_context = {"titulo": "Cadastrar Tipo de Processo"}

    def form_valid(self, form):
        messages.success(self.request, "Tipo de processo cadastrado com sucesso!")
        return super().form_valid(form)


class TipoProcessoUpdateView(LoginRequiredMixin, UpdateView):
    model = TipoProcesso
    form_class = TipoProcessoForm
    template_name = "juridico/tipo_processo_form.html"
    success_url = reverse_lazy("listar_tipos")
    extra_context = {"titulo": "Editar Tipo de Processo"}

    def get_queryset(self):
        return TipoProcesso.objects.filter(ativo=True)

    def form_valid(self, form):
        messages.success(self.request, "Tipo de processo atualizado com sucesso!")
        return super().form_valid(form)


class TipoProcessoDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = TipoProcesso
    template_name = "juridico/tipo_processo_delete.html"
    success_url = reverse_lazy("listar_tipos")

    def get_queryset(self):
        return TipoProcesso.objects.filter(ativo=True)

    def form_valid(self, form):
        # soft delete, só marco como inativo e não chamo o super()
        self.object.ativo = False
        self.object.save()
        messages.success(self.request, "Tipo de processo excluído com sucesso!")
        return HttpResponseRedirect(self.get_success_url())

    def test_func(self):
        return self.request.user.eh_admin



class ProcessoListView(LoginRequiredMixin, ListView):
    model = Processo
    template_name = "juridico/processos.html"
    context_object_name = "processos"

    def get_queryset(self):
        # começo só com os processos ativos
        processos = Processo.objects.filter(ativo=True)

        numero = self.request.GET.get("numero")
        cliente = self.request.GET.get("cliente")
        tipo = self.request.GET.get("tipo")

        if numero:
            processos = processos.filter(numero__icontains=numero)
        if cliente:
            # o select manda o id do cliente, então comparo com o cliente_id
            processos = processos.filter(cliente_id=cliente)
        if tipo:
            processos = processos.filter(tipo_processo_id=tipo)

        return processos

    def get_context_data(self, **kwargs):
        # pego o que o Django já manda pro html e acrescento as listas dos selects
        context = super().get_context_data(**kwargs)
        context["lista_clientes"] = Cliente.objects.filter(ativo=True)
        context["lista_tipos"] = TipoProcesso.objects.filter(ativo=True)
        return context


class ProcessoCreateView(LoginRequiredMixin, CreateView):
    model = Processo
    # o ProcessoForm já filtra cliente e tipo ativos no __init__, então continua funcionando
    form_class = ProcessoForm
    template_name = "juridico/processo_form.html"
    success_url = reverse_lazy("listar_processos")
    extra_context = {"titulo": "Cadastrar Processo"}

    def form_valid(self, form):
        messages.success(self.request, "Processo cadastrado com sucesso!")
        return super().form_valid(form)


class ProcessoUpdateView(LoginRequiredMixin, UpdateView):
    model = Processo
    form_class = ProcessoForm
    template_name = "juridico/processo_form.html"
    success_url = reverse_lazy("listar_processos")
    extra_context = {"titulo": "Editar Processo"}

    def get_queryset(self):
        return Processo.objects.filter(ativo=True)

    def form_valid(self, form):
        messages.success(self.request, "Processo atualizado com sucesso!")
        return super().form_valid(form)


class ProcessoDetailView(LoginRequiredMixin, DetailView):
    # essa tela junta tudo que está ligado ao processo
    model = Processo
    template_name = "juridico/processo_detalhe.html"
    context_object_name = "processo"

    def get_queryset(self):
        # só abre processo ativo, senão dá erro 404
        return Processo.objects.filter(ativo=True)

    def get_context_data(self, **kwargs):
        # pego o que o Django já manda pro html e acrescento as outras tabelas
        context = super().get_context_data(**kwargs)
        # a sentença é 1:1, então pode existir uma ou nenhuma
        # o first() devolve a sentença ou None se não tiver
        context["sentenca"] = Sentenca.objects.filter(processo=self.object).first()
        # prazos e andamentos são 1:N, então pode ter vários
        context["prazos"] = Prazo.objects.filter(processo=self.object, ativo=True)
        context["andamentos"] = Andamento.objects.filter(processo=self.object, ativo=True)
        return context


class ProcessoDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Processo
    template_name = "juridico/processo_delete.html"
    success_url = reverse_lazy("listar_processos")

    def get_queryset(self):
        return Processo.objects.filter(ativo=True)

    def form_valid(self, form):
        self.object.ativo = False
        self.object.save()
        messages.success(self.request, "Processo excluído com sucesso!")
        return HttpResponseRedirect(self.get_success_url())

    def test_func(self):
        return self.request.user.eh_admin



class SentencaCreateView(LoginRequiredMixin, CreateView):
    model = Sentenca
    form_class = SentencaForm
    template_name = "juridico/sentenca_form.html"
    extra_context = {"titulo": "Cadastrar Sentença"}

    def form_valid(self, form):
        # o formulário não tem o campo processo, então pego ele pela URL
        # o self.kwargs["pk"] é o número que veio na rota
        processo = get_object_or_404(Processo, pk=self.kwargs["pk"], ativo=True)
        # como é 1:1, cada processo só pode ter uma sentença
        # se já tem, aviso e não deixo criar outra
        if Sentenca.objects.filter(processo=processo).exists():
            messages.error(self.request, "Este processo já possui sentença.")
            return HttpResponseRedirect(reverse("detalhe_processo", args=[processo.pk]))
        # ligo a sentença ao processo antes de salvar
        form.instance.processo = processo
        messages.success(self.request, "Sentença cadastrada com sucesso!")
        return super().form_valid(form)

    def get_success_url(self):
        # depois de salvar volta pra tela do processo
        # uso reverse e não reverse_lazy porque aqui já é na hora de usar
        return reverse("detalhe_processo", args=[self.object.processo_id])


class SentencaUpdateView(LoginRequiredMixin, UpdateView):
    model = Sentenca
    form_class = SentencaForm
    template_name = "juridico/sentenca_form.html"
    extra_context = {"titulo": "Editar Sentença"}

    def form_valid(self, form):
        messages.success(self.request, "Sentença atualizada com sucesso!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("detalhe_processo", args=[self.object.processo_id])


class SentencaDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    # aqui eu apago de verdade e não uso soft delete
    # porque se a sentença ficasse só inativa, o 1:1 não deixaria criar outra
    model = Sentenca
    template_name = "juridico/sentenca_delete.html"

    def form_valid(self, form):
        messages.success(self.request, "Sentença excluída com sucesso!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("detalhe_processo", args=[self.object.processo_id])

    def test_func(self):
        # só deixo entrar quem é admin, o user comum recebe erro 403
        return self.request.user.eh_admin



# calcula a data final somando dias úteis a partir de uma data de início
def calcular_data_final(data_inicio, dias_uteis):
    data_atual = data_inicio
    dias_contados = 0

    while dias_contados < dias_uteis:
        data_atual += timedelta(days=1)
        if data_atual.weekday() < 5:
            dias_contados += 1

    return data_atual


class PrazoListView(LoginRequiredMixin, ListView):
    model = Prazo
    template_name = "juridico/prazos.html"
    context_object_name = "prazos"

    def get_queryset(self):
        prazos = Prazo.objects.filter(ativo=True)

        processo = self.request.GET.get("processo")
        data_de = self.request.GET.get("data_de")
        data_ate = self.request.GET.get("data_ate")

        if processo:
            # o select manda o id do processo
            prazos = prazos.filter(processo_id=processo)
        if data_de:
            # gte quer dizer maior ou igual, ou seja, a partir dessa data
            prazos = prazos.filter(data_final__gte=data_de)
        if data_ate:
            # lte quer dizer menor ou igual, ou seja, até essa data
            prazos = prazos.filter(data_final__lte=data_ate)

        return prazos

    def get_context_data(self, **kwargs):
        # acrescento a lista de processos pro select
        context = super().get_context_data(**kwargs)
        context["lista_processos"] = Processo.objects.filter(ativo=True)
        return context


class PrazoCreateView(LoginRequiredMixin, CreateView):
    model = Prazo
    form_class = PrazoForm
    template_name = "juridico/prazo_form.html"
    success_url = reverse_lazy("listar_prazos")
    extra_context = {"titulo": "Cadastrar Prazo"}

    def form_valid(self, form):
        # a data_final não está no formulário, quem calcula é o sistema
        # o commit=False monta o objeto mas ainda não grava no banco
        prazo = form.save(commit=False)
        prazo.data_final = calcular_data_final(prazo.data_inicio, prazo.dias_uteis)
        # agora que a data está calculada eu salvo
        prazo.save()
        # como não usei o super(), guardo o objeto e redireciono na mão
        self.object = prazo
        messages.success(self.request, "Prazo cadastrado com sucesso!")
        return HttpResponseRedirect(self.get_success_url())


class PrazoUpdateView(LoginRequiredMixin, UpdateView):
    model = Prazo
    form_class = PrazoForm
    template_name = "juridico/prazo_form.html"
    success_url = reverse_lazy("listar_prazos")
    extra_context = {"titulo": "Editar Prazo"}

    def get_queryset(self):
        return Prazo.objects.filter(ativo=True)

    def form_valid(self, form):
        # calculo de novo, porque a data de início ou os dias podem ter mudado
        prazo = form.save(commit=False)
        prazo.data_final = calcular_data_final(prazo.data_inicio, prazo.dias_uteis)
        prazo.save()
        self.object = prazo
        messages.success(self.request, "Prazo atualizado com sucesso!")
        return HttpResponseRedirect(self.get_success_url())


class PrazoDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Prazo
    template_name = "juridico/prazo_delete.html"
    success_url = reverse_lazy("listar_prazos")

    def get_queryset(self):
        return Prazo.objects.filter(ativo=True)

    def form_valid(self, form):
        self.object.ativo = False
        self.object.save()
        messages.success(self.request, "Prazo excluído com sucesso!")
        return HttpResponseRedirect(self.get_success_url())

    def test_func(self):
        # só deixo entrar quem é admin, o user comum recebe erro 403
        return self.request.user.eh_admin



class AndamentoListView(LoginRequiredMixin, ListView):
    model = Andamento
    template_name = "juridico/andamentos.html"
    context_object_name = "andamentos"

    def get_queryset(self):
        andamentos = Andamento.objects.filter(ativo=True)

        processo = self.request.GET.get("processo")
        descricao = self.request.GET.get("descricao")

        if processo:
            andamentos = andamentos.filter(processo_id=processo)
        if descricao:
            andamentos = andamentos.filter(descricao__icontains=descricao)

        return andamentos

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["lista_processos"] = Processo.objects.filter(ativo=True)
        return context


class AndamentoCreateView(LoginRequiredMixin, CreateView):
    model = Andamento
    form_class = AndamentoForm
    template_name = "juridico/andamento_form.html"
    success_url = reverse_lazy("listar_andamentos")
    extra_context = {"titulo": "Cadastrar Andamento"}

    def form_valid(self, form):
        messages.success(self.request, "Andamento cadastrado com sucesso!")
        return super().form_valid(form)


class AndamentoUpdateView(LoginRequiredMixin, UpdateView):
    model = Andamento
    form_class = AndamentoForm
    template_name = "juridico/andamento_form.html"
    success_url = reverse_lazy("listar_andamentos")
    extra_context = {"titulo": "Editar Andamento"}

    def get_queryset(self):
        return Andamento.objects.filter(ativo=True)

    def form_valid(self, form):
        messages.success(self.request, "Andamento atualizado com sucesso!")
        return super().form_valid(form)


class AndamentoDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Andamento
    template_name = "juridico/andamento_delete.html"
    success_url = reverse_lazy("listar_andamentos")

    def get_queryset(self):
        return Andamento.objects.filter(ativo=True)

    def form_valid(self, form):
        self.object.ativo = False
        self.object.save()
        messages.success(self.request, "Andamento excluído com sucesso!")
        return HttpResponseRedirect(self.get_success_url())

    def test_func(self):
        # só deixo entrar quem é admin, o user comum recebe erro 403
        return self.request.user.eh_admin