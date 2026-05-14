import logging

from django.shortcuts import render
from .models import Project, Technology
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404
from .forms import ContactForm
from .email import send_contact_email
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

                try:
                    send_contact_email(name=name, email=email, message=message)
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
