import json
import unittest
from unittest import mock

from najva_api_client.najva import Najva


class NajvaTests(unittest.TestCase):
    def setUp(self):
        self.client = Najva()
        self.client.apikey = "test-api-key"
        self.client.token = "test-token"

    @mock.patch("najva_api_client.najva.requests.request")
    def test_get_onesignal_accounts_uses_instance_token(self, request):
        request.return_value.text = "[]"

        self.assertEqual(self.client.get_onesignal_accounts(), "[]")

        args, kwargs = request.call_args
        self.assertEqual(args[0], "GET")
        self.assertEqual(kwargs["headers"]["authorization"], "Token test-token")

    @mock.patch("najva_api_client.najva.requests.request")
    def test_get_segments_uses_instance_credentials(self, request):
        request.return_value.text = "[]"

        self.client.get_segments()

        args, kwargs = request.call_args
        self.assertIn("test-api-key", args[1])
        self.assertEqual(kwargs["headers"]["authorization"], "Token test-token")

    @mock.patch("najva_api_client.najva.requests.request")
    def test_send_to_users_serializes_with_json_module(self, request):
        request.return_value.text = "ok"

        self.client.send_to_users(
            "title", "body", "https://example.com", "icon", ["sub"]
        )

        _, kwargs = request.call_args
        payload = json.loads(kwargs["data"])
        self.assertEqual(payload["title"], "title")
        self.assertEqual(payload["subscriber_tokens"], ["sub"])
        self.assertEqual(payload["url"], "https://example.com")

    @mock.patch("najva_api_client.najva.requests.request")
    def test_send_to_all_keeps_click_url(self, request):
        request.return_value.text = "ok"

        self.client.send_to_all("title", "body", "https://example.com", "icon")

        _, kwargs = request.call_args
        payload = json.loads(kwargs["data"])
        self.assertEqual(payload["url"], "https://example.com")
        self.assertEqual(kwargs["url"], "https://app.najva.com/api/v1/notifications/")


if __name__ == "__main__":
    unittest.main()
