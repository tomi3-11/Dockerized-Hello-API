from django.test import TestCase, SimpleTestCase

# Create your tests here.

class HelloAPITESTCASE(SimpleTestCase):
    def test_url_exists(self):
        response = self.client.get('/api/hello/')
        self.assertEqual(response.status_code, 200)
