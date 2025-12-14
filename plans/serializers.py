from rest_framework import serializers
from .models import FitnessPlan

class FitnessPlanSerializer(serializers.ModelSerializer):
    trainer = serializers.StringRelatedField()
    
    class Meta:
        model = FitnessPlan
        fields = '__all__'