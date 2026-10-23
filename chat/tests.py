
from unittest.mock import patch

from rest_framework.test import APITestCase


class ChatAPITests(APITestCase):
    def test_local_question_returns_success_without_calling_gemini(self):
        with patch("chat.views.generate_answer") as mock_generate:
            response = self.client.post(
                "/api/v1/chat/",
                {"message": "What did Heng do at Wing Bank?"},
                format="json",
            )

        self.assertEqual(response.status_code, 200)
        self.assertIn("answer", response.data)
        self.assertIn("note", response.data)
        mock_generate.assert_not_called()

    def test_empty_message_returns_bad_request(self):
        response = self.client.post(
            "/api/v1/chat/",
            {"message": ""},
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_missing_message_returns_bad_request(self):
        response = self.client.post(
            "/api/v1/chat/",
            {},
            format="json",
        )

        self.assertEqual(response.status_code, 400)
