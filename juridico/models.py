from django.db import models

#Tabela do Cliente 
class Cliente(models.Model):
    nome = models.CharField("Nome", max_length=100)
    telefone = models.CharField("Telefone", max_length=20)
    email = models.EmailField("E-mail")
    ativo = models.BooleanField("Ativo", default=True)
    

    def __str__(self):
        return self.nome # mostra o nome do cliente em vez de Cliente object

# tabela de categorias de processos 
class TipoProcesso(models.Model):
    nome = models.CharField("Tipo de Processo", max_length=50)
    ativo = models.BooleanField("Ativo", default=True)

    def __str__(self):
        return self.nome

#Tabela do Processo Juridicos
class Processo(models.Model):
    numero = models.CharField("Numero do Processo", max_length=30)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, verbose_name="Cliente")
    tipo_processo = models.ForeignKey(TipoProcesso, on_delete=models.CASCADE,verbose_name="Tipo de Processo")
    ativo = models.BooleanField("Ativo", default=True)

    def __str__(self):
        return self.numero

# tabela de prazos vinculados a um processo
class Prazo(models.Model):
    processo = models.ForeignKey(Processo, on_delete=models.CASCADE, verbose_name="Processo")
    data_inicio = models.DateField("Data de Inicio")
    dias_uteis = models.IntegerField("Quantidade de Dias Úteis")
    data_final = models.DateField("Data Final", null=True, blank=True) # aqui ele vai ser calculado automaticamente pelo sistema
    ativo = models.BooleanField("Ativo", default=True)

    def __str__(self):
        return f"Prazo do Processo {self.processo.numero}"

# Tabela de andamentos historio de um processo
class Andamento(models.Model):
    processo = models.ForeignKey(Processo, on_delete=models.CASCADE, verbose_name="Processo")
    data = models.DateField("Data")
    descricao = models.TextField("Descrição")
    ativo = models.BooleanField("Ativo", default=True)
    
#Define como o objeto aparece quando impresso
    def __str__(self):
        return f"Andamento de {self.processo.numero} em {self.data}"

class Sentenca(models.Model):
    # o related_name deixa eu fazer processo.sentenca depois
    processo = models.OneToOneField(Processo, on_delete=models.CASCADE, related_name="sentenca", verbose_name="Processo")
    data = models.DateField("Data da Sentença")
    # choices cria uma lista fixa de opções, vira um select no formulário   
    resultado = models.CharField(
        "Resultado",
        max_length=20,
        choices=[
            ("procedente", "Procedente"),
            ("improcedente", "Improcedente"),
            ("parcial", "Parcialmente procedente"),
        ],
    )
    # blank=True deixa a descrição ficar vazia
    descricao = models.TextField("Descrição", blank=True)

    def __str__(self):
        # é o texto que aparece quando eu imprimo o objeto
        return f"Sentença do processo {self.processo.numero}"



    

