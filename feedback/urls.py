from django.urls import path
from .views import ResumeFeedbackView

urlpatterns = [
    path(
        "feedback/",
        ResumeFeedbackView.as_view(),
        name="resume-feedback",
    ),
]