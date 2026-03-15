from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from .models import Book


class BookTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='admin',
            password='1234'
        )

        res = self.client.post('/api/token/', {
            'username': 'admin',
            'password': '1234'
        })

        token = res.data['access']

        self.client.credentials(
            HTTP_AUTHORIZATION='Bearer ' + token
        )

        Book.objects.create(
            title='Python',
            author='Ali',
            price=100,
            pages=200,
            year=2023
        )

        Book.objects.create(
            title='Django',
            author='Vali',
            price=200,
            pages=300,
            year=2024
        )

    def test_all_books(self):
        res = self.client.get('/api/books/')
        self.assertEqual(len(res.data), 2)

    def test_filter_books(self):
        res = self.client.get('/api/books/?author=Ali')
        self.assertEqual(len(res.data), 1)