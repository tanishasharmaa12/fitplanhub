from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import FitnessPlan
from rest_framework.permissions import IsAuthenticated
from .serializers import FitnessPlanSerializer
from subscriptions.models import Subscription
from trainers.models import TrainerFollow


class TrainerPlanView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role != 'TRAINER':
            return Response({'error': 'Only trainers can create plans'})

        serializer = FitnessPlanSerializer(data=request.data) 

        if serializer.is_valid():
            serializer.save(trainer=request.user)
            return Response(serializer.data)

        return Response(serializer.errors)

    def put(self, request, pk):
        plan = FitnessPlan.objects.get(id=pk, trainer=request.user)
        serializer = FitnessPlanSerializer(plan, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):
        plan = FitnessPlan.objects.get(id=pk, trainer=request.user)
        plan.delete()
        return Response({'message': 'Plan deleted'})
  
class PlanDetailView(APIView):
    permission_classes = [IsAuthenticated]


    def get(self, request, pk):
        plan = FitnessPlan.objects.get(id=pk)
        subscribed = Subscription.objects.filter(user=request.user, plan=plan).exists()


        if subscribed:
            serializer = FitnessPlanSerializer(plan)
            return Response(serializer.data)
        return Response({
                'title': plan.title,
                'trainer': plan.trainer.username,
                'price': plan.price
                })
        
class UserFeedView(APIView):
    permission_classes = [IsAuthenticated]


    def get(self, request):
        followed_trainers = TrainerFollow.objects.filter(user=request.user).values_list('trainer', flat=True)
        plans = FitnessPlan.objects.filter(trainer__in=followed_trainers)
        data = []
        for plan in plans:
            purchased = Subscription.objects.filter(user=request.user, plan=plan).exists()
            data.append({
                'title': plan.title,
                'trainer': plan.trainer.username,
                'price': plan.price,
                'purchased': purchased
                })
        return Response(data)