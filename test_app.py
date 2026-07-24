import unittest
from app import app

class AIGuardianTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_pages(self):
        pages = ['/', '/about', '/components', '/dashboard', '/prediction', '/alerts', '/control', '/reports', '/team', '/contact']
        for page in pages:
            response = self.app.get(page)
            self.assertEqual(response.status_code, 200, f"Failed on page {page}")

    def test_sensor_data_api(self):
        response = self.app.get('/sensor-data')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("ph", data)
        self.assertIn("tds", data)
        self.assertIn("prediction", data)

    def test_predict_api(self):
        response = self.app.get('/predict')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("overall_quality", data)
        self.assertIn("confidence", data)

    def test_control_api(self):
        response = self.app.post('/control', json={"action": "motor", "value": True})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "success")

    def test_alerts_api(self):
        response = self.app.get('/alerts', headers={'Accept': 'application/json'})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "success")

        # Also test /api/alerts
        response_api = self.app.get('/api/alerts')
        self.assertEqual(response_api.status_code, 200)
        self.assertEqual(response_api.get_json()["status"], "success")

    def test_report_api(self):
        response = self.app.get('/report?type=daily')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("title", data)

if __name__ == '__main__':
    unittest.main()
