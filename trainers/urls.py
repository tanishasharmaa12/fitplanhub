from django.urls import path
from .views import FollowTrainerView

urlpatterns = [
    path('follow/<int:trainer_id>/', FollowTrainerView.as_view()),
]