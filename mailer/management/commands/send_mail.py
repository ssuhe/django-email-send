from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.utils import timezone
import socket

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Doesn't have to be reachable — just used to get the right interface
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    finally:
        s.close()
    return ip

class Command(BaseCommand):
    help = "Send daily report email"

    def handle(self, *args, **kwargs):
        send_mail(
            subject="Daily Report",
            message=f"Id {get_local_ip()}",
            from_email="no-reply@example.com",
            recipient_list=["1998bsuhe@gmail.com"],
            fail_silently=False,
        )
        self.stdout.write(self.style.SUCCESS("✅ Ip sent!"))