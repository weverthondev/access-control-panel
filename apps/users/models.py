from django.db import models
from django.contrib.auth.models import AbstractUser
from apps.permissions.models import Role


class CustomUser(AbstractUser):
    """
    Modelo customizado de usuário que estende o User padrão do Django.
    
    AbstractUser já inclui: username, email, first_name, last_name, 
    password, is_active, is_staff, is_superuser, etc.
    
    Adicionamos campos específicos do nosso projeto.
    """
    
    role = models.ForeignKey(
        Role,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        verbose_name='Papel (Role)'
    )
    
    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='Telefone'
    )
    
    is_email_verified = models.BooleanField(
        default=False,
        verbose_name='Email Verificado'
    )
    
    last_login_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Último Login'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Criado em'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Atualizado em'
    )
    
    def __str__(self):
        return f"{self.get_full_name() or self.username}"
    
    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
        ordering = ['-created_at']
