from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from apps.access_logs.models import LoginAttempt
from apps.permissions.decorators import admin_only, manager_or_admin, role_required_multiple


@require_http_methods(["GET", "POST"])
def login_view(request):
    """
    View de login do sistema.
    
    GET: retorna o formulário de login
    POST: processa o login do usuário
    """
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        # Django autentica o usuário com username e senha
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Usuário está correto
            login(request, user)  # Cria a sessão
            
            # Registra tentativa bem-sucedida no banco de dados
            LoginAttempt.objects.create(
                user=user,
                username=username,
                status='success',
                ip_address=get_client_ip(request)
            )
            
            return redirect('dashboard')  # Redireciona para o dashboard
        else:
            # Usuário ou senha incorretos
            LoginAttempt.objects.create(
                username=username,
                status='failure',
                ip_address=get_client_ip(request),
                failure_reason='Invalid credentials'
            )
            
            # Retorna o formulário com mensagem de erro
            return render(request, 'login.html', {
                'error': 'Usuário ou senha incorretos'
            })
    
    # GET: apenas retorna o formulário em branco
    return render(request, 'login.html')


@login_required(login_url='login')
def dashboard_view(request):
    """
    Dashboard principal do sistema.
    
    @login_required: só usuários logados podem acessar
    """
    context = {
        'user': request.user,
        'role': request.user.role,
    }
    return render(request, 'dashboard.html', context)


@login_required
def logout_view(request):
    """
    Logout do usuário.
    Encerra a sessão e redireciona para login.
    """
    logout(request)
    return redirect('login')


def get_client_ip(request):
    """
    Função auxiliar para pegar o IP do cliente.
    Importante para auditoria.
    """
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


@admin_only
def admin_panel(request):
    """
    Painel exclusivo para administradores.
    """
    context = {
        'user': request.user,
        'message': 'Bem-vindo ao painel administrativo!'
    }
    return render(request, 'admin_panel.html', context)


@manager_or_admin
def gerenciar_usuarios(request):
    """
    Gerenciar usuários (Manager e Admin podem acessar).
    """
    from apps.users.models import CustomUser
    users = CustomUser.objects.all()
    
    context = {
        'user': request.user,
        'users': users,
    }
    return render(request, 'manage_users.html', context)


@role_required_multiple('admin', 'manager')
def visualizar_logs(request):
    """
    Visualizar logs de login (Admin e Manager podem acessar).
    """
    from apps.access_logs.models import LoginAttempt
    logs = LoginAttempt.objects.all()[:50]  # Últimos 50 logs
    
    context = {
        'user': request.user,
        'logs': logs,
    }
    return render(request, 'view_logs.html', context)