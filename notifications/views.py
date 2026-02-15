from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Notification
from .utils import send_notification
from django.http import HttpResponse

# Create your views here.
@login_required
def notification_list(request):
    notifications = Notification.objects.filter(
        receiver=request.user
    ).order_by("-created_at")

    return render(request, "notifications/notifications.html", {
        "notifications": notifications
    })


def test_notification(request):
    send_notification(request.user, request.user, "Test notification ")
    return HttpResponse("Sent!")