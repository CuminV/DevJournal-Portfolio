from django.test import TestCase, override_settings
from django.urls import reverse
from unittest.mock import patch
from .models import Project, ProjectImage, Technology
from .forms import ContactForm
from requests import HTTPError
from .email import BREVO_SMTP_EMAIL_URL, BrevoEmailError, send_contact_email


class ProjectListViewTests(TestCase):
    def test_index_page_returns_200(self):
        response = self.client.get(reverse('projects:index'))
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'projects/index.html')

    def test_index_page_handles_visible_technology_without_image(self):
        Technology.objects.create(name='Django', slug='django')

        response = self.client.get(reverse('projects:index'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Django')

    def test_contact_form_preserves_values_after_validation_error(self):
        response = self.client.post(reverse('projects:index'), {
            'name': 'J',
            'email': 'not-an-email',
            'message': 'Short',
            'contact_hp': '',
        })

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'value="J"')
        self.assertContains(response, 'value="not-an-email"')
        
class ProjectDetailViewTests(TestCase):
    def test_project_detail_page_returns_200(self):
        project = Project.objects.create(
            title='Test Project',
            slug="test-project",
            short_description='This is a test project.',
        )
        
        response = self.client.get(reverse('projects:project_detail', args=[project.slug] 
                                           )
                                   )
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'projects/project_detail.html')
        self.assertContains(response, 'Test Project')

    def test_hidden_project_detail_page_returns_404(self):
        project = Project.objects.create(
            title='Hidden Project',
            slug='hidden-project',
            short_description='This project should not be public.',
            visible=False,
        )

        response = self.client.get(reverse('projects:project_detail', args=[project.slug]))

        self.assertEqual(response.status_code, 404)

    def test_project_detail_handles_related_images_without_files(self):
        technology = Technology.objects.create(name='Django', slug='django')
        project = Project.objects.create(
            title='Test Project',
            slug='test-project',
            short_description='This is a test project.',
        )
        project.technologies.add(technology)
        ProjectImage.objects.create(project=project)

        response = self.client.get(reverse('projects:project_detail', args=[project.slug]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Django')
        

class ContastFormTests(TestCase):
    def test_contact_form_is_valid_with_correct_data(self):
        form = ContactForm(data={
            'name': 'John Doe',
            'email': 'john.doe@example.com',
            'message': 'Hello, this is a test message.',    
            })
        
        self.assertTrue(form.is_valid())
        
        
    def test_contact_form_is_invalid_with_incorrect_data(self):
        form = ContactForm(data={
            'name': '',
            'email': 'invalid-email',
            'message': 'Short',
        })
        
        self.assertFalse(form.is_valid())


class ContactEmailTests(TestCase):
    @override_settings(
        BREVO_API_KEY='test-brevo-key',
        DEFAULT_FROM_EMAIL='from@example.com',
        MY_EMAIL='owner@example.com',
    )
    @patch('projects.email.requests.post')
    def test_send_contact_email_uses_brevo_api(self, mock_post):
        mock_post.return_value.raise_for_status.return_value = None

        send_contact_email(
            name='John Doe',
            email='john.doe@example.com',
            message='Hello, this is a test message.',
        )

        mock_post.assert_called_once()
        url = mock_post.call_args.args[0]
        kwargs = mock_post.call_args.kwargs

        self.assertEqual(url, BREVO_SMTP_EMAIL_URL)
        self.assertEqual(kwargs['headers']['api-key'], 'test-brevo-key')
        self.assertEqual(kwargs['json']['sender']['email'], 'from@example.com')
        self.assertEqual(kwargs['json']['to'][0]['email'], 'owner@example.com')
        self.assertEqual(kwargs['json']['replyTo']['email'], 'john.doe@example.com')
        self.assertIn('Hello, this is a test message.', kwargs['json']['textContent'])

    @override_settings(
        BREVO_API_KEY='test-brevo-key',
        DEFAULT_FROM_EMAIL='from@example.com',
        MY_EMAIL='owner@example.com',
    )
    @patch('projects.email.requests.post')
    def test_send_contact_email_includes_brevo_error_details(self, mock_post):
        mock_post.return_value.status_code = 401
        mock_post.return_value.text = '{"message":"unauthorized"}'
        mock_post.return_value.raise_for_status.side_effect = HTTPError('401 Client Error')

        with self.assertRaisesMessage(BrevoEmailError, 'Brevo API error 401'):
            send_contact_email(
                name='John Doe',
                email='john.doe@example.com',
                message='Hello, this is a test message.',
            )
        
