from django import forms
from .models import Atividades, Usuario

class AtividadeForm(forms.ModelForm):
    class Meta:
        model = Atividades
        fields = "__all__"

class CadastroForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ["nome","idade", "matricula", "perfil"]
    username = forms.CharField(max_length=100)
    senha = forms.CharField(widget=forms.PasswordInput)