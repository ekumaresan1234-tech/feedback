from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import ResumeFeedback
from .serializers import ResumeFeedbackSerializer
from .utils import generate_feedback


class ResumeFeedbackView(generics.ListCreateAPIView):

    serializer_class = ResumeFeedbackSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return ResumeFeedback.objects.all()

    def perform_create(self, serializer):
        resume = self.request.data.get("resume_text")

        feedback = generate_feedback(resume)

        serializer.save(
            resume_text=resume,
            score=feedback["score"],
            strengths=feedback["strengths"],
            weaknesses=feedback["weaknesses"],
            suggestions=feedback["suggestions"],
        )