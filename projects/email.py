import requests
from django.conf import settings


BREVO_SMTP_EMAIL_URL = 'https://api.brevo.com/v3/smtp/email'


class BrevoEmailError(Exception):
    pass


def send_contact_email(*, name: str, email: str, message: str) -> None:
    subject = f'Django DevJournal | Portfolio from {name}'
    body = f'You have received a new message from {name} ({email}):\n\n{message}'

    payload = {
        'sender': {
            'email': settings.DEFAULT_FROM_EMAIL,
        },
        'to': [
            {
                'email': settings.MY_EMAIL,
            },
        ],
        'replyTo': {
            'email': email,
            'name': name,
        },
        'subject': subject,
        'textContent': body,
    }

    response = requests.post(
        BREVO_SMTP_EMAIL_URL,
        headers={
            'accept': 'application/json',
            'api-key': settings.BREVO_API_KEY,
            'content-type': 'application/json',
        },
        json=payload,
        timeout=10,
    )
    try:
        response.raise_for_status()
    except requests.HTTPError as exc:
        raise BrevoEmailError(
            f'Brevo API error {response.status_code}: {response.text}'
        ) from exc
