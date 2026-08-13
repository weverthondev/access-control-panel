from django.db import models
from django.conf import settings


class LoginAttempt(models.Model):
    """
    Registra todas as tentativas de login no sistema.
    Importante para auditoria, segurança e análise de comportamento.
    """
    
    STATUS_CHOICES = [
        ('success', 'Sucesso'),
        ('failure', 'Falha'),
        ('blocked', 'Bloqueado'),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='login_attempts',
        verbose_name='Usuário'
    )
    
    username = models.CharField(
        max_length=150,
        verbose_name='Username Tentado'
    )
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='failure',
        verbose_name='Status'
    )
    
    ip_address = models.GenericIPAddressField(
        verbose_name='Endereço IP'
    )
    
    user_agent = models.TextField(
        blank=True,
        verbose_name='User Agent (Browser)'
    )
    
    timestamp = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Data e Hora'
    )
    
    failure_reason = models.CharField(
        max_length=255,
        blank=True,
        verbose_name='Motivo da Falha'
    )
    
    def __str__(self):
        return f"{self.username} - {self.status} - {self.timestamp}"
    
    class Meta:
        verbose_name = 'Tentativa de Login'
        verbose_name_plural = 'Tentativas de Login'
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['username', '-timestamp']),
            models.Index(fields=['user', '-timestamp']),
            models.Index(fields=['ip_address', '-timestamp']),
        ]
