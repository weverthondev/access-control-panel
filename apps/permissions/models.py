from django.db import models

class Role(models.Model):
    """
    Define os papéis (níveis) de acesso no sistema.
    Admin, Manager e User comum.
    """
    ROLE_CHOICES = [
        ('admin', 'Administrador'),
        ('manager', 'Gerente'),
        ('user', 'Usuário Comum')
    ]

    name = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        unique=True,
        verbose_name='Nome da Role'
    )
    description = models.TextField(verbose_name='Descrição')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Criado em')
    
    def __str__(self):
        return self.get_name_display()

    class Meta:
        ordering = ['name']
        verbose_name = 'Role'
        verbose_name_plural = 'Roles'


class Permission(models.Model):
    """
    Define as permissões específicas do sistema.
    Ex: can_delete_user, can_view_logs, etc.
    
    Uma Role pode ter múltiplas Permissions.
    """
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Nome da Permissão'
    )
    description = models.TextField(verbose_name='Descrição')
    
    # Muitas roles podem ter a mesma permissão
    roles = models.ManyToManyField(
        Role,
        related_name='permissions',
        verbose_name='Roles com esta permissão'
    )
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Criado em')
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Permissão'
        verbose_name_plural = 'Permissões'
