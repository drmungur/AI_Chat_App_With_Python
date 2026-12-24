"""Unit tests for the OpenAI chat helper."""

import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import ai_helper


class SendMessageTests(unittest.TestCase):
    @patch.dict(os.environ, {"AI_HELPER_MODEL": "test-model"})
    @patch("ai_helper.env_set_up.get_api_key", return_value="test-key")
    @patch("ai_helper.OpenAI")
    def test_sends_trimmed_message_with_configured_model(
        self, openai_class, get_api_key
    ):
        client = openai_class.return_value
        client.chat.completions.create.return_value.choices = [
            SimpleNamespace(message=SimpleNamespace(content="  Hello back!  "))
        ]

        result = ai_helper.send_message("  Hello  ")

        openai_class.assert_called_once_with(api_key="test-key")
        get_api_key.assert_called_once_with()
        client.chat.completions.create.assert_called_once_with(
            model="test-model",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Hello"},
            ],
        )
        self.assertEqual(result, "Hello back!")

    @patch("ai_helper.OpenAI")
    def test_rejects_empty_message_before_creating_client(self, openai_class):
        with self.assertRaisesRegex(ValueError, "Message cannot be empty"):
            ai_helper.send_message("   ")

        openai_class.assert_not_called()

    @patch.dict(os.environ, {}, clear=True)
    @patch("ai_helper.env_set_up.get_api_key", return_value="test-key")
    @patch("ai_helper.OpenAI")
    def test_uses_default_model_when_no_override_is_set(
        self, openai_class, get_api_key
    ):
        client = openai_class.return_value
        client.chat.completions.create.return_value.choices = [
            SimpleNamespace(message=SimpleNamespace(content=None))
        ]

        result = ai_helper.send_message("Hi")

        self.assertEqual(result, "")
        self.assertEqual(
            client.chat.completions.create.call_args.kwargs["model"],
            "gpt-4o-mini",
        )


if __name__ == "__main__":
    unittest.main()
