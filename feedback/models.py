from django.db import models

class ResumeFeedback(models.Model):
    resume_text = models.TextField()
    score = models.IntegerField()
    strengths = models.TextField()
    weaknesses = models.TextField()
    suggestions = models.TextField()

    def __str__(self):
        return f"Resume Feedback {self.id}"