from django.contrib import admin
from django.urls import path
from apps.dashboard.views import (
    login_view, dashboard_view, logout_view,
    admin_panel, gerenciar_usuarios, visualizar_logs
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # URLs de autenticação
    path('', login_view, name='login'),  # página raiz vai para login
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('logout/', logout_view, name='logout'),

    # URLs protegidas por role
    path('admin-panel/', admin_panel, name='admin_panel'),
    path('gerenciar-usuarios/', gerenciar_usuarios, name='gerenciar_usuarios'),
    path('visualizar-logs/', visualizar_logs, name='visualizar_logs'),
]