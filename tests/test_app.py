import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from app import app

class TestApp(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_eval_endpoint_exists(self):
        """Testing the endpoint /eval existence"""
        response = self.app.post('/eval', json={'code': '1+1'})
        self.assertEqual(response.status_code, 200)

    def test_deserialize_endpoint_exists(self):
        """Testing the endpoint /deserialize existence"""
        response = self.app.post('/deserialize', data=b'test')
        self.assertEqual(response.status_code, 200)

    
if __name__ == '__main__':
    unittest.main()
