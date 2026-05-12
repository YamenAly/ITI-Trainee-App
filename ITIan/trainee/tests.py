import io
from PIL import Image
from django.test import TestCase
from django.urls import reverse
from .models import Trainee
from course.models import Course
from django.core.files.uploadedfile import SimpleUploadedFile

def get_test_image():
    file = io.BytesIO()
    image = Image.new('RGB', size=(100, 100), color=(155, 0, 0))
    image.save(file, 'jpeg')
    file.name = 'test.jpg'
    file.seek(0)
    return SimpleUploadedFile(file.name, file.read(), content_type='image/jpeg')

class TraineeFormTest(TestCase):
    def setUp(self):
        # Create a course for the trainee
        self.course = Course.objects.create(name="Python", code="PY101", track="SD")

    def test_trainee_add_form_get(self):
        """Test that the add-form page loads correctly."""
        response = self.client.get(reverse('Trainee_add_form'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'trainee/trainee_add.html')
        self.assertIn('form', response.context)

    def test_trainee_add_form_post_valid(self):
        """Test that submitting valid data creates a trainee and redirects."""
        image = get_test_image()
        
        data = {
            'name': 'John Doe',
            'age': 25,
            'degree': 90.5,
            'image': image,
            'course': self.course.ID
        }
        
        response = self.client.post(reverse('Trainee_add_form'), data=data)
        
        # Check for redirect to Trainee_List
        self.assertRedirects(response, reverse('Trainee_List'))
        
        # Verify trainee was created in DB
        self.assertTrue(Trainee.objects.filter(name='John Doe').exists())
        trainee = Trainee.objects.get(name='John Doe')
        self.assertEqual(trainee.age, 25)
        self.assertEqual(trainee.course, self.course)

    def test_trainee_add_form_post_invalid(self):
        """Test that submitting invalid data doesn't create a trainee and shows errors."""
        data = {
            'name': '',  # Invalid: name is required
            'age': 'not-a-number', # Invalid: age must be int
            'degree': 100.5, # Invalid: max_digits is 4, but degree should be <= 99.99 for 2 digits before decimal
            'course': self.course.ID
        }
        
        response = self.client.post(reverse('Trainee_add_form'), data=data)
        
        # Should stay on the same page with status 200 (re-rendering form with errors)
        self.assertEqual(response.status_code, 200)
        
        # Verify no trainee was created
        self.assertFalse(Trainee.objects.filter(name='').exists())
        
        # Check for errors in context
        form = response.context['form']
        self.assertTrue(form.errors)
        self.assertIn('name', form.errors)
        self.assertIn('age', form.errors)
        self.assertIn('degree', form.errors)
