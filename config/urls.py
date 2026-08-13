from django.contrib import admin
from django.urls import path
from apps.dashboard.views import login_view, dashboard_view, logout_view

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # URLs de autenticação
    path('', login_view, name='login'),  # página raiz vai para login
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('logout/', logout_view, name='logout'),
]