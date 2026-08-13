from functools import wraps
from django.http import HttpResponseForbidden
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required


def role_required(required_role):
    """
    Decorator que verifica se o usuário tem a role necessária.
    
    Uso:
        @role_required('admin')
        def admin_view(request):
            ...
    
    Args:
        required_role: string com o nome da role ('admin', 'manager', 'user')
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            # Se o usuário não está logado, @login_required já o redireciona
            
            # Verifica se o usuário tem uma role
            if not hasattr(request.user, 'role') or request.user.role is None:
                return HttpResponseForbidden(
                    "Sua conta não tem uma role atribuída. Contate um administrador."
                )
            
            # Compara a role do usuário com a role necessária
            if request.user.role.name == required_role:
                return view_func(request, *args, **kwargs)
            else:
                return HttpResponseForbidden(
                    f"Você precisa ser '{required_role}' para acessar esta página. "
                    f"Sua role atual: '{request.user.role.get_name_display()}'"
                )
        
        return wrapper
    return decorator


def role_required_multiple(*required_roles):
    """
    Decorator que verifica se o usuário tem UMA DAS roles necessárias.
    
    Uso:
        @role_required_multiple('admin', 'manager')
        def admin_or_manager_view(request):
            # Só admin e manager podem acessar
            ...
    
    Args:
        *required_roles: variáveis com os nomes das roles permitidas
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            # Verifica se o usuário tem uma role
            if not hasattr(request.user, 'role') or request.user.role is None:
                return HttpResponseForbidden(
                    "Sua conta não tem uma role atribuída. Contate um administrador."
                )
            
            # Verifica se a role do usuário está na lista de roles permitidas
            if request.user.role.name in required_roles:
                return view_func(request, *args, **kwargs)
            else:
                roles_str = ', '.join(required_roles)
                return HttpResponseForbidden(
                    f"Você precisa ser um de: {roles_str} para acessar esta página. "
                    f"Sua role atual: '{request.user.role.get_name_display()}'"
                )
        
        return wrapper
    return decorator


def admin_only(view_func):
    """
    Decorator simples que só deixa 'admin' acessar.
    
    Uso:
        @admin_only
        def admin_panel(request):
            ...
    """
    return role_required('admin')(view_func)


def manager_or_admin(view_func):
    """
    Decorator que permite 'admin' e 'manager'.
    
    Uso:
        @manager_or_admin
        def gerenciar_usuarios(request):
            ...
    """
    return role_required_multiple('admin', 'manager')(view_func)