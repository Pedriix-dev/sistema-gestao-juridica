from django import forms
from juridico.models import Cliente, TipoProcesso, Processo, Prazo, Andamento, Sentenca

# estou criando uma classe chamada ClienteForm, q vai herdar de Forms.ModelForm
class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente # estou fazendo a conexao entre form e cliente
        fields = ("nome", "telefone", "email")

class TipoProcessoForm(forms.ModelForm):
    #qual model o formulário representa
    class Meta:
        model = TipoProcesso
        fields = ("nome",)

# form de Processo cliente e tipo_processo viram <select> automático, por serem ForeignKey
class ProcessoForm(forms.ModelForm):
    class Meta:
        model = Processo
        fields = ("numero", "cliente", "tipo_processo")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['cliente'].queryset = Cliente.objects.filter(ativo=True)
        self.fields['tipo_processo'].queryset = TipoProcesso.objects.filter(ativo=True)

#form de Prazo minha data_final fica de fora, pq vai ser calculada automaticamente, não digitada
class PrazoForm(forms.ModelForm):
    class Meta:
        model = Prazo
        fields = ("processo", "data_inicio", "dias_uteis")
        widgets = {
            "data_inicio": forms.DateInput(attrs={"type": "date"})
        }

class AndamentoForm(forms.ModelForm):
    class Meta:
        model = Andamento
        fields = ("processo", "data", "descricao")
        widgets = {
            "data": forms.DateInput(attrs={"type": "date"})
        }

# formulário da sentença
# o campo processo não entra aqui, porque eu pego ele pela URL na view
class SentencaForm(forms.ModelForm):
    class Meta:
        model = Sentenca
        fields = ("data", "resultado", "descricao")
        widgets = {
            # type date mostra o calendário no navegador
            "data": forms.DateInput(attrs={"type": "date"})
        }