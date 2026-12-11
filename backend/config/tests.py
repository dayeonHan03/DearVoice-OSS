from django.test import SimpleTestCase


class HealthEndpointTest(SimpleTestCase):
    """컨테이너 healthcheck 와 k8s probe 가 호출하는 /health/"""

    def test_returns_ok_without_login(self):
        res = self.client.get("/health/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.content.decode(), "ok")
