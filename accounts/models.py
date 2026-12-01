from django.db import models
from django.contrib.auth.models import AbstractUser

#criando os meus usuario, estou herdando,
# e tbm estou colocando campos extras 
class CustomerUser(AbstractUser):
    data_nascimento = models.DateField(
        "Data Nascimento",
        null=True,
        blank=True
    )

    cpf = models.CharField(
        "CPF",
        max_length=11,
        unique=True,
        null=True,
        blank=True
    )

    # nível de acesso do usuário, o padrão é user comum
    nivel = models.CharField(
        "Nível",
        max_length=10,
        choices=[("admin", "Administrador"), ("user", "Usuário")], 
        default="user",
    )

    # property deixa eu usar user.eh_admin sem parênteses, no html e nas views
    # é admin se o nível for admin ou se for o superusuário do Django
    @property
    def eh_admin(self):
        return self.nivel == "admin" or self.is_superuser