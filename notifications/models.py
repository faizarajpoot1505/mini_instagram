from django.db import models
from django.contrib.auth.models import User
from posts.models import Posts

# Create your models here.
class Notification(models.Model):
    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="sent_notifications"
    )

    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    post = models.ForeignKey(
        Posts,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    message = models.TextField(default="")

    created_at = models.DateTimeField(auto_now_add=True)

    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.sender} -> {self.receiver}"