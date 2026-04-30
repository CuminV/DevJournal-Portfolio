from django.shortcuts import render, redirect
from .models import Project
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404
from django.core.mail import EmailMessage
from .forms import ContactForm
from django.conf import settings
from honeypot.decorators import check_honeypot

@check_honeypot
def project_list(request: HttpRequest):
    projects = Project.objects.all()
    success = False

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            subject = f'Django DevJournal | Portfolio from {name}'
            body = f'You have received a new message from {name} ({email}):\n\n{message}'

            email_message = EmailMessage(
                subject=subject,
                body=body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[settings.MY_EMAIL],
                reply_to=[email],
            )
            email_message.send(fail_silently=False)
            success = True
            form = ContactForm()
    else:
        form = ContactForm()

    return render(request, 'projects/index.html', {
        'projects': projects,
        'form': form,
        'success': success,
    })

def project_detail(request: HttpRequest, slug: str) -> HttpResponse:
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'projects/project_detail.html', {'project': project})
