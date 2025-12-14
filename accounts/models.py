from django.db import models
from django.contrib.auth.models import AbstractUser
#creating custom user model
class User(AbstractUser):            
    ROLE_CHOICES = (
        ('USER', 'User'),
        ('TRAINER', 'Trainer'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='USER')