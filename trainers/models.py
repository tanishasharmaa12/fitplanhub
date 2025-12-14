from django.db import models
from accounts.models import User

class TrainerFollow(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'USER'})
    trainer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers', limit_choices_to={'role': 'TRAINER'})

class Meta:
    unique_together = ('user', 'trainer')