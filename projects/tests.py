from django.test import TestCase
from django.urls import reverse
from .models import Project
from .forms import ContactForm


class ProjectListViewTests(TestCase):
    def test_index_page_returns_200(self):
        response = self.client.get(reverse('projects:index'))
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'projects/index.html')
        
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
        
