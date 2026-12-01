from django.contrib import admin

from juridico.models import Cliente, TipoProcesso, Processo, Prazo, Andamento,Sentenca


#Registro do Cliente no admin
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nome", "telefone", "email")

admin.site.register(Cliente, ClienteAdmin)

# Registro do TipoProcesso no admin
class TipoProcessoAdmin(admin.ModelAdmin):
    list_display = ("nome",)

admin.site.register(TipoProcesso, TipoProcessoAdmin)


# Registro do Processo no admin
class ProcessoAdmin(admin.ModelAdmin):
    list_display = ("numero", "cliente", "tipo_processo")

admin.site.register(Processo, ProcessoAdmin)

# Registro do Prazo no admin
class PrazoAdmin(admin.ModelAdmin):
    list_display = ("processo", "data_inicio", "dias_uteis", "data_final")

admin.site.register(Prazo, PrazoAdmin)

# Registro do andamento no admin
class AndamentoAdmin(admin.ModelAdmin):
    list_display = ("processo", "data", "descricao")

admin.site.register(Andamento, AndamentoAdmin)

class SentencaAdmin(admin.ModelAdmin):
    list_display = ("processo", "data", "resultado")

admin.site.register(Sentenca, SentencaAdmin)