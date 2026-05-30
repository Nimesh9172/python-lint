from rest_framework import status
from rest_framework.test import APITestCase


class ApiEndpointTests(APITestCase):
    def test_hello_endpoint(self):
        response = self.client.get('/api/hello/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.data,
            {'message': 'Hello from Django REST Framework!'},
        )

    def test_status_endpoint(self):
        response = self.client.get('/api/status/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {'status': 'ok', 'service': 'mysite-api'})

    def test_echo_endpoint(self):
        response = self.client.post('/api/echo/', {'name': 'Django'}, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {'you_sent': {'name': 'Django'}})
