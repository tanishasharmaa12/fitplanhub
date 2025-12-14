from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import TrainerFollow
from accounts.models import User

class FollowTrainerView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, trainer_id):
        trainer = User.objects.get(id=trainer_id, role='TRAINER')
        follow, created = TrainerFollow.objects.get_or_create(user=request.user, trainer=trainer)
        if created:
            return Response({'message': 'Successfully followed the trainer'})
        return Response({'message': 'Already following this trainer'})

    def delete(self, request, trainer_id):
        trainer = User.objects.get(id=trainer_id, role='TRAINER')
        follow = TrainerFollow.objects.filter(user=request.user, trainer=trainer)
        if follow.exists():
            follow.delete()
            return Response({'message': 'Successfully unfollowed the trainer'})
        return Response({'message': 'You are not following this trainer'})
