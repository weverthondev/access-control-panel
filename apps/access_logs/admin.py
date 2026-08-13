from django.contrib import admin
from .models import LoginAttempt


@admin.register(LoginAttempt)
class LoginAttemptAdmin(admin.ModelAdmin):
    list_display = ('username', 'status', 'ip_address', 'timestamp', 'user')
    list_filter = ('status', 'timestamp', 'ip_address')
    search_fields = ('username', 'user__username', 'ip_address')
    readonly_fields = ('timestamp', 'username', 'ip_address', 'user_agent')
    
    fieldsets = (
        ('Informações do Acesso', {
            'fields': ('user', 'username', 'status', 'timestamp')
        }),
        ('Detalhes Técnicos', {
            'fields': ('ip_address', 'user_agent', 'failure_reason')
        }),
    )
    
    ordering = ('-timestamp',)
    
    def has_add_permission(self, request):
        """Não permite adicionar manualmente, apenas pelo sistema"""
        return False
    
    def has_delete_permission(self, request, obj=None):
        """Permite delete apenas para admin"""
        return request.user.is_superuser
