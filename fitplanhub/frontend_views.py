from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from accounts.models import User
from plans.models import FitnessPlan
from subscriptions.models import Subscription
from trainers.models import TrainerFollow
from django.contrib.auth.decorators import login_required


# CREATING LANDING PAGE
def landing(request):
    plans = FitnessPlan.objects.all()
    return render(request, 'landing.html', {'plans': plans})


# MY SIGNUP
def signup_view(request):
    if request.method == 'POST':
        User.objects.create_user(
            username=request.POST['username'],
            email=request.POST['email'],
            password=request.POST['password'],
            role=request.POST['role']
        )
        return redirect('/login/')
    return render(request, 'signup.html')


# MYY LOGIN
def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('/')
    return render(request, 'login.html')


# MY LOGOUT
def logout_view(request):
    logout(request)
    return redirect('/login/')


# TRAINER DASHBOARD
@login_required
def trainer_dashboard(request):
    if request.user.role != 'TRAINER':
        return redirect('/')

    if request.method == 'POST':
        FitnessPlan.objects.create(
            trainer=request.user,
            title=request.POST['title'],
            description=request.POST['description'],
            price=request.POST['price'],
            duration=request.POST['duration']
        )

    plans = FitnessPlan.objects.filter(trainer=request.user)
    return render(request, 'trainer_dashboard.html', {'plans': plans})

# PLAN DETAIL
@login_required
def plan_detail(request, id):
    plan = FitnessPlan.objects.get(id=id)
    subscribed = Subscription.objects.filter(user=request.user, plan=plan).exists()
    is_following = TrainerFollow.objects.filter(
        user=request.user,
        trainer=plan.trainer
    ).exists()

    if request.method == 'POST':
        if 'subscribe' in request.POST:
            Subscription.objects.get_or_create(user=request.user, plan=plan)
        elif 'follow' in request.POST:
            TrainerFollow.objects.get_or_create(user=request.user, trainer=plan.trainer)
        elif 'unfollow' in request.POST:
            TrainerFollow.objects.filter(user=request.user, trainer=plan.trainer).delete()

        return redirect(f'/plan/{id}/')

    return render(request, 'plan_detail.html', {
        'plan': plan,
        'subscribed': subscribed,
        'is_following': is_following
    })


# USER FEED
@login_required
def user_feed(request):
    followed = TrainerFollow.objects.filter(user=request.user).values_list('trainer', flat=True)
    plans = FitnessPlan.objects.filter(trainer__in=followed)

    feed = []
    for plan in plans:
        feed.append({
            'title': plan.title,
            'trainer': plan.trainer.username,
            'purchased': Subscription.objects.filter(user=request.user, plan=plan).exists()
        })

    return render(request, 'feed.html', {'plans': feed})
