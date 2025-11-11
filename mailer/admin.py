from django.contrib import admin
from mailer.models import Email, EmailTemplate

admin.site.register(Email)
admin.site.register(EmailTemplate)
