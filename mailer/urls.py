from django.urls import path
from mailer.views import read, create, update, delete, send_email,receipts

urlpatterns = [
    path("", read, name="read"),
    path("create", create, name="create"),
    path("<int:mail_id>/update", update, name="update"),
    path("<int:mail_id>/delete", delete, name="delete"),
    path("send_email", send_email, name="send_email"),
    path("receipts", receipts, name="receipts")
]
