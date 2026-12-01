from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()

# formulário de cadastro de usuário, usado na tela de signup baseado no CustomerUser
class AccountSignupForm(forms.ModelForm):
    # campo extra, não existe direto no CustomerUser  é só pra pedir a senha no formulário
    password = forms.CharField(label="Senha", max_length=50, widget=forms.PasswordInput())
    #qual model esse fomr representa
    class Meta:
        model = User
        fields = ("username", "email", "data_nascimento", "cpf", "password")
        widgets = {
            "data_nascimento": forms.DateInput(attrs={"type": "date"})
        }