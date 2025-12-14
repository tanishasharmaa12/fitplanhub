#this is the main url of project 
from django.contrib import admin
from django.urls import path, include
from .frontend_views import (
    landing, signup_view, login_view,
    logout_view, trainer_dashboard,
    plan_detail, user_feed
)

urlpatterns = [
    path('admin/', admin.site.urls),                          #admin page
    path('api/accounts/', include('accounts.urls')),       #accounts app urls
    path('api/plans/', include('plans.urls')),             #plans app urls
    path('api/', include('subscriptions.urls')),          #subscriptions app urls
    path('api/', include('trainers.urls')),                 #trainers app urls
    path('api/', include('plans.feed_urls')),
    path('', landing),
    path('signup/', signup_view),
    path('login/', login_view),
    path('logout/', logout_view),

    path('trainer/', trainer_dashboard),
    path('plan/<int:id>/', plan_detail),
    path('feed/', user_feed),
]
