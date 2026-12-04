# Sistema de Gestão de Atividades

Aplicação web desenvolvida em **Python** com **Django** para gerenciamento de usuários, perfis de acesso e acompanhamento ou conclusão de atividades.

## Funcionalidades

A partir da estrutura da aplicação `portal`, o sistema contempla:

* **Autenticação de Usuários:** Tela de login integrada ao sistema de autenticação do Django (`registration/login.html`) e controle de acesso (`not_autorized.html`).
* **Gestão de Usuários e Perfis:** Modelos estruturados para `Perfil` e `Usuario` vinculados ao usuário autenticável do Django.
* **Controle de Atividades:** Visualização de atividades (`atividades.html`), cadastro (`cadastro.html`) e fluxo de conclusão com registro de ressalvas (`concluir.html`).
* **Painel Administrativo (`/admin/`):** Gerenciamento interno de perfis, usuários e atividades.
* **Script de Inicialização Rápida (`servidor.bat`):** Atalho em lote para execução local do servidor em ambiente Windows[cite: 1].

## Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Framework:** Django
* **Banco de Dados:** SQLite3 (`db.sqlite3`)
* **Front-end:** HTML5, CSS3, Django Templates e arquivos estáticos (`static/imagens/`)[cite: 1]

## Estrutura do Repositório

```text
gestao/
├── gestao/                  # Configurações globais do projeto Django
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── portal/                  # Aplicação principal do sistema de gestão
│   ├── migrations/          # Migrações do banco de dados (Perfil, Usuario, Atividades)
│   ├── templates/           # Páginas HTML (base, home, atividades, cadastro, concluir, login)
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── static/                  # Recursos estáticos
│   └── imagens/
│       └── login.jpg
├── db.sqlite3               # Banco de dados SQLite local
├── manage.py                # Utilitário CLI do Django
└── servidor.bat             # Script para iniciar o servidor no Windows
```[cite: 1]

## Como Executar Localmente

### 1. Clone o repositório
```bash
git clone [https://github.com/GabFoxzin/gestao.git](https://github.com/GabFoxzin/gestao.git)
cd gestao
