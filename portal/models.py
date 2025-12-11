from django.db import models
from django.contrib.auth.models import User

STATUS_DAS_ATIVIDADES = (
    ("0","Pendente"),
    ("1","Processada"),
    ("2","Realizada com resalvas"),
    ("3","Realizada com sucesso"),
)

class Perfil(models.Model):
    class Meta:
        verbose_name = "PERFIL"
        verbose_name_plural = "PERFIS"

    nome = models.CharField("Nome do perfil", max_length=15)

    def __str__(self):
        return str(self.pk)+ " - "+self.nome

class Usuario(models.Model):
    class Meta:
        verbose_name = "USUÁRIO"
        verbose_name_plural = "USUÁRIOS"
    
    nome = models.CharField("Nome do usuario", max_length=15)
    idade = models.IntegerField("Idade do usuario", default=18)
    matricula = models.IntegerField("Matricula do usuario")
    perfil = models.ForeignKey(Perfil, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.nome + " - " +str(self.matricula)
    
class Atividades(models.Model):
    class Meta:
        verbose_name = "ATIVIDADE DO COLABORADOR"
        verbose_name_plural = "ATIVIDADES DO COLABORADOR"

    realizado_por = models.ForeignKey(Usuario, related_name="realizado", on_delete=models.CASCADE, null=True, blank=True)
    descricao = models.TextField("Descrição da Atividade realizada pelo colaborador", max_length=5000)
    criado_por = models.ForeignKey(Usuario, related_name="criado", on_delete=models.CASCADE, null=True, blank=True)
    status = models.CharField("Status da atividade", choices=STATUS_DAS_ATIVIDADES)
    resalvas = models.TextField("Descrição de possíveis ressalvas na realização da Atividade", max_length=5000, blank=True, null=True)

    def GetStatus(self):
        return STATUS_DAS_ATIVIDADES[int(self.status)][1]

    def __str__(self):
        return "Atividade: {} - {} ['{}']".format(self.pk, self.descricao, STATUS_DAS_ATIVIDADES[int(self.status)][1])