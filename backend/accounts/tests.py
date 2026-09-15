from django.test import TestCase

from .forms import CustomUserCreationForm
from .models import User


class AccountFlowTests(TestCase):
    def test_user_registration_form_validates_and_creates_user(self):
        form = CustomUserCreationForm(
            data={
                'username': 'alice',
                'email': 'alice@example.com',
                'phone_number': '0712345678',
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            }
        )

        self.assertTrue(form.is_valid(), form.errors)
        user = form.save()
        self.assertTrue(User.objects.filter(username='alice').exists())
        self.assertEqual(user.email, 'alice@example.com')
