from django.urls import path
from .views import TrainerPlanView

urlpatterns = [
    path('trainer/plans/', TrainerPlanView.as_view(), name='trainer-plans'),
    path('update/', TrainerPlanView.as_view(), name='update-plan'),
]