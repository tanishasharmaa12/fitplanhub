from django.db import models
from accounts.models import User
from plans.models import FitnessPlan


class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'USER'})
    plan = models.ForeignKey(FitnessPlan, on_delete=models.CASCADE)
    subscribed_at = models.DateTimeField(auto_now_add=True)

class Meta:
    unique_together = ('user', 'plan')