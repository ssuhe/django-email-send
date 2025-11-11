from django.db import models
from django.utils.translation import gettext_lazy as _


class Email(models.Model):
    class StatusChoices(models.TextChoices):
        SUCCESS = "S", _("success")
        PENDING = "P", _("pending")
        FAILURE = "F", _("failure")

    to = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    body = models.TextField(max_length=1000)
    status = models.CharField(
        max_length=1, choices=StatusChoices.choices, default=StatusChoices.PENDING
    )


class EmailTemplate(models.Model):
    description = models.TextField(max_length=100)
    text = models.TextField(max_length=500)
