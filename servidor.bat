@echo off
py manage.py makemigrations
py manage.py migrate
echo Iniciando a criacao dos Perfis...
python manage.py shell --command "from portal.models import Perfil;p=Perfil(nome='Administrador');p.save();p=Perfil(nome='Gestor');p.save();p=Perfil(nome='Colaborador');p.save()"
echo Perfis criados...
echo -------------------------------
python manage.py shell --command "from django.contrib.auth.models import Group;Group.objects.get_or_create(name='Gestores')"
python manage.py shell -c "from django.contrib.auth.models import Group, Permission; from django.contrib.contenttypes.models import ContentType; from portal.models import Atividades; group_name = 'Gestores'; group, created = Group.objects.get_or_create(name=group_name); content_type = ContentType.objects.get_for_model(Atividades); perms = Permission.objects.filter(content_type=content_type, codename__in=[f'{act}_{content_type.model}' for act in ['add', 'change', 'delete', 'view']]); group.permissions.add(*perms); print(f'Permissões de CRUD para Atividades adicionadas ao grupo {group_name}.')"
echo Criando Admin --- Stefan Lucas ...
py manage.py createsuperuser
echo Criando Usuario no portal...
python manage.py shell --command "from django.contrib.auth.models import User;from portal.models import Usuario, Perfil;u = Usuario(nome='Stefan Lucas',idade=28,matricula=100,perfil=Perfil.objects.get(nome='Administrador'),user=User.objects.get(pk=1));u.save();"
start http://localhost:8000
python manage.py runserver
code .