from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User

class AccountsViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.username = 'testuser'
        self.password = 'password'
        self.user = User.objects.create_user(username=self.username, password=self.password)

    def test_login_view(self):
        response = self.client.post(reverse('accounts:login'), {
            'username': self.username,
            'password': self.password,
        })
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('public:match_list'))
        self.assertTrue(self.client.session['_auth_user_id'])

    def test_login_view_with_invalid_credentials(self):
        response = self.client.post(reverse('accounts:login'), {
            'username': self.username,
            'password': 'wrongpassword',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse('_auth_user_id' in self.client.session)

    def test_logout_view(self):
        self.client.login(username=self.username, password=self.password)
        response = self.client.post(reverse('accounts:logout'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('public:match_list'))
        self.assertFalse('_auth_user_id' in self.client.session)
