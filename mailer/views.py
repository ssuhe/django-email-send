from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from mailer.models import EmailTemplate, Email
from django.core.mail import send_mail as django_send_mail


def read(request):

    description = request.GET.get("description") or ""
    text = request.GET.get("text") or ""

    email_template_queryset = EmailTemplate.objects

    email_templates = email_template_queryset.filter(
        description__icontains=description, text__icontains=text
    ).all()

    context = {
        "email_templates": email_templates,
        "total": len(email_templates),
        "description": description,
        "text": text,
    }

    template = loader.get_template("mailer/template_list.html")
    return HttpResponse(template.render(context, request))


def create(request):
    template = loader.get_template("mailer/template_form.html")
    context = {
        "submitter": "登録",
    }

    if request.method == "GET":
        return HttpResponse(template.render(context, request))

    if request.method == "POST":
        description = request.POST.get("description")
        text = request.POST.get("text")

        email_template = EmailTemplate.objects.create(
            description=description, text=text
        )

        return HttpResponseRedirect(f"/mailer/{email_template.id}/update")

    return HttpResponse("failed")


def update(request, mail_id):
    email_template = EmailTemplate.objects.get(id=mail_id)
    if request.method == "GET":
        template = loader.get_template("mailer/template_form.html")
        context = {
            "submitter": "更新",
            "edit_form": True,
            "delete_action": f"/mailer/{mail_id}/delete",
            "template_id": email_template.id,
            "description": email_template.description,
            "text": email_template.text,
        }
        return HttpResponse(template.render(context, request))

    if request.method == "POST":
        description = request.POST.get("description")
        text = request.POST.get("text")

        email_template.description = description
        email_template.text = text
        email_template.save()

        return HttpResponseRedirect(f"/mailer/{mail_id}/update")

    return HttpResponse("failed")


def delete(request, mail_id):
    email_template = EmailTemplate.objects.get(id=mail_id)
    email_template.delete()
    return HttpResponseRedirect("/mailer/")


def send_email(request):
    # django_send_mail(
    #     "Subject here",
    #     "Here is the message.",
    #     "no-reply@django.com",
    #     ["1998bsuhe@gmail.com"],
    #     fail_silently=False,
    # )
    if request.method == "GET":
        template = loader.get_template("mailer/email_form.html")
        return HttpResponse(template.render({}, request))
    
    if request.method == "POST":
        to = request.POST.get("to")
        title = request.POST.get("title")
        text = request.POST.get("text")


        to = [e.strip() for e in to.strip().split(",")]

        receipt = django_send_mail(
            title,
            text,
            "no-reply@django.com",
            to,
            fail_silently=False,
        )

        status = "p"
        if receipt > 0:
            status = "s"
        else:
            status = "f"

        for target in to:
            Email.objects.create(
                to = target,
                title = title,
                body = text,
                status = status
            )

        return HttpResponseRedirect("/mailer/receipts")


def receipts(request):
    template = loader.get_template("mailer/email_list.html")

    title = request.GET.get("title") or ""
    body = request.GET.get("body") or ""
    
    emails = Email.objects.filter(title__icontains=title,body__icontains=body)

    context = {
        "emails": emails,
        "title": title,
        "body": body,
        "total": len(emails)
    }


    return HttpResponse(template.render(context, request))