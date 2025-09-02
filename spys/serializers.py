from rest_framework import serializers
from .models import Spy

class SpySerializer(serializers.ModelSerializer):
    class Meta:
        model = Spy
        fields = ('first_name', 'last_name', 'badge_no', 'code_name', 'location', 'secret_mission')