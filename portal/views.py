from django.db.models import Q
from django.contrib import messages
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.models import User, Group
from .models import Usuario, Perfil, Atividades, STATUS_DAS_ATIVIDADES
from .forms import AtividadeForm, CadastroForm

def Home(request):
    if request.user.is_authenticated:
        return redirect("atividades")
    else:
        return redirect("login")

def ListarAtividades(request):
    if request.user.is_authenticated:
        usuario = Usuario.objects.get(user__username = request.user.username) #pega o usuario do portal pelo nome de usuario do django
        if usuario.perfil.nome == "Administrador":
            lista = list(Atividades.objects.all()) #Cria uma lista com as atividades cadastradas
        elif usuario.perfil.nome == "Gestor":
            lista = list(Atividades.objects.filter(Q(criado_por=usuario) | Q(realizado_por=usuario))) #Cria uma lista com as atividades cadastradas
        else:
            lista = list(Atividades.objects.filter(realizado_por=usuario)) #Cria uma lista com as atividades cadastradas
        lista = reversed(lista) #reverte a lista para mostrar a mais recente primeiro
        return render(request, "atividades.html", {
            "usuario":usuario, #transfere para o HTML o usuario encontrado
            "atividades":lista, #transfere a lista de atividades para o HTML
        })
    else:
        return redirect("home")

def Concluir(request, id, msg=None):
    if request.user.is_authenticated:
        usuario = Usuario.objects.get(user__username = request.user.username) #pega o usuario do portal pelo nome de usuario do django
        atividade = get_object_or_404(Atividades, id=id) #Verifica se existe uma atividade com o ID passado. E Pega a atividade pelo ID passado pela URL
        if request.method == "GET":
            form = AtividadeForm(instance=atividade)
            return render(request, "concluir.html", {
                "usuario":usuario,
                "atividade":atividade, #Transfere para a atividade encontrada para o HTML
                "form":form,
                "msg":msg
            })
        elif request.method == "POST":
            form = AtividadeForm(request.POST, instance=atividade)
            if form.is_valid():
                form.save()
                messages.success(request, "Sucesso: Atualizações salvas!")
            else:
                messages.error(request, "Erro: Edição não foram salvas!")
            return redirect("concluir", id=id)
    else:
        return redirect("home")
    
def CadastrarUsuario(request):
    user = request.user
    if user.is_authenticated:
        if user.is_superuser:
            if request.method == "GET":
                form = CadastroForm()
                return render(request, 'cadastro.html', {"form":form})
            elif request.method == "POST":
                user = User()
                user.username = request.POST["username"]
                user.set_password(request.POST["senha"])
                user.save()
                if request.POST["perfil"] == "2":
                    user.is_staff = True
                    grupo = Group.objects.get(name="Gestores")
                    user.groups.add(grupo)
                if request.POST["perfil"] == "1":
                    user.is_staff = True
                    user.is_superuser = True
                user.save()

                usuario = Usuario()
                usuario.nome = request.POST["nome"]
                usuario.idade = request.POST["idade"]
                usuario.perfil = Perfil.objects.get(pk=int(request.POST["perfil"]))
                usuario.matricula = request.POST["matricula"]
                usuario.user = user
                usuario.save()
                return redirect("home")
        else:
            return render(request, 'not_autorized.html')
    else:
        return redirect("home")