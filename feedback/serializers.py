from rest_framework import serializers
from .models import ResumeFeedback


class ResumeFeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeFeedback
        fields = "__all__"