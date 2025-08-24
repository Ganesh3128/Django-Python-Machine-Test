from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Client(TimeStampedModel):
    client_name = models.CharField(max_length=255, unique=True)
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='clients_created')

    def __str__(self):
        return self.client_name

class Project(TimeStampedModel):
    project_name = models.CharField(max_length=255)
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='projects')
    users = models.ManyToManyField(User, related_name='projects', blank=True)
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='projects_created')

    class Meta:
        unique_together = ('project_name', 'client')

    def __str__(self):
        return f"{self.project_name} ({self.client.client_name})"
