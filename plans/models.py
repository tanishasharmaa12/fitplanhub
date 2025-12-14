from django.db import models
from accounts.models import User

class FitnessPlan(models.Model):
    trainer = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'TRAINER'})
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    duration = models.IntegerField(help_text="Duration in days")