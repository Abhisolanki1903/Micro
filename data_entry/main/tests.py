from django.test import TestCase
from django.urls import reverse
from .models import Sample, SamplePoint, Attribute, Observation
from django.contrib.auth.models import User

class DataEntryViewTest(TestCase):

    def setUp(self):
        # Create a sample
        self.sample = Sample.objects.create(name='Test Sample')
        # Create a sample point
        self.sample_point = SamplePoint.objects.create(sample=self.sample, name='Test Sample Point')
        # Create an attribute
        self.attribute = Attribute.objects.create(name='Test Attribute', limit='Test Limit')
        # Create a regular user
        self.user = User.objects.create_user(username='testuser', password='password')
        # Create an admin user
        self.admin_user = User.objects.create_superuser(username='admin', password='password', email='admin@example.com')

    def test_data_entry_view_authenticated(self):
        self.client.login(username='testuser', password='password')
        response = self.client.get(reverse('data_entry'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'main/data_entry.html')

    def test_data_entry_view_unauthenticated(self):
        response = self.client.get(reverse('data_entry'))
        self.assertRedirects(response, '/login/?next=/')

    def test_data_submission_as_regular_user(self):
        self.client.login(username='testuser', password='password')
        data = {
            f'dot_{self.sample_point.id}_{self.attribute.id}': 'test dot',
        }
        response = self.client.post(reverse('data_entry'), data)
        self.assertEqual(response.status_code, 302)
        observation = Observation.objects.get(sample_point=self.sample_point, attribute=self.attribute)
        self.assertEqual(observation.dot, 'test dot')
        self.assertEqual(observation.created_by, self.user)
        self.assertEqual(observation.last_modified_by, self.user)

    def test_data_update_as_regular_user_fail(self):
        self.client.login(username='testuser', password='password')
        Observation.objects.create(
            sample_point=self.sample_point,
            attribute=self.attribute,
            dot='initial dot',
            created_by=self.admin_user,
            last_modified_by=self.admin_user
        )
        data = {
            f'dot_{self.sample_point.id}_{self.attribute.id}': 'updated dot',
        }
        response = self.client.post(reverse('data_entry'), data, follow=True)
        self.assertEqual(response.status_code, 200)
        observation = Observation.objects.get(sample_point=self.sample_point, attribute=self.attribute)
        self.assertEqual(observation.dot, 'initial dot')
        self.assertContains(response, 'You do not have permission to edit existing entries.')

    def test_data_update_as_admin_user_success(self):
        self.client.login(username='admin', password='password')
        Observation.objects.create(
            sample_point=self.sample_point,
            attribute=self.attribute,
            dot='initial dot',
            created_by=self.user,
            last_modified_by=self.user
        )
        data = {
            f'dot_{self.sample_point.id}_{self.attribute.id}': 'updated dot',
        }
        response = self.client.post(reverse('data_entry'), data)
        self.assertEqual(response.status_code, 302)
        observation = Observation.objects.get(sample_point=self.sample_point, attribute=self.attribute)
        self.assertEqual(observation.dot, 'updated dot')
        self.assertEqual(observation.last_modified_by, self.admin_user)
