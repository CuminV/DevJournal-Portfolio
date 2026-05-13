import logging

from django.shortcuts import render
from .models import Project, Technology
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404
from django.core.mail import EmailMessage
from .forms import ContactForm
from django.conf import settings
from honeypot.decorators import check_honeypot
from django_ratelimit.decorators import ratelimit


logger = logging.getLogger(__name__)


@ratelimit(key='ip', rate='1/h', method='POST', block=False)
@check_honeypot
def project_list(request: HttpRequest):
    projects = Project.objects.filter(visible=True)
    technologies = Technology.objects.filter(visible=True)
    success = False
    rate_limited = False
    email_error = False

    if request.method == 'POST':
        if getattr(request, 'limited', False):
            rate_limited = True
            form = ContactForm()
        else:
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
                try:
                    email_message.send(fail_silently=False)
                except Exception:
                    logger.exception('Failed to send contact form email.')
                    email_error = True
                else:
                    success = True
                    form = ContactForm()
    else:
        form = ContactForm()
    return render(request, 'projects/index.html', {
        'projects': projects,
        'technologies': technologies,
        'form': form,
        'success': success,
        'rate_limited': rate_limited,
        'email_error': email_error,
        })

def project_detail(request: HttpRequest, slug: str) -> HttpResponse:
    project = get_object_or_404(Project, slug=slug, visible=True)
    return render(request, 'projects/project_detail.html', {'project': project})
