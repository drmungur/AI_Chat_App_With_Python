"""Tests for AI Helper conversation persistence."""

import json
import os
import tempfile
import unittest
from unittest.mock import patch

import main


class ConversationPersistenceTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.temp_dir.name, "conversation.json")
        file_patch = patch.object(main, "FILE_NAME", self.path)
        file_patch.start()
        self.addCleanup(file_patch.stop)
        self.addCleanup(self.temp_dir.cleanup)

    def test_save_and_load_conversation(self):
        messages = [
            {"time": "2026-12-24T10:00:00", "author": "user", "content": "Hello"},
            {"time": "2026-12-24T10:00:00", "author": "assistant", "content": "Hi"},
        ]
        main.save_to_file(messages)
        with open(self.path, encoding="utf-8") as saved:
            self.assertEqual(json.load(saved), messages)
        with patch("builtins.print") as printer:
            main.load_latest_chat()
        self.assertTrue(any("Hello" in str(call) for call in printer.call_args_list))
        self.assertTrue(any("Hi" in str(call) for call in printer.call_args_list))

    def test_load_missing_conversation_is_safe(self):
        with patch("builtins.print") as printer:
            main.load_latest_chat()
        printer.assert_called_once_with("No saved conversation found.")

    def test_delete_conversation(self):
        with open(self.path, "w", encoding="utf-8") as saved:
            saved.write("[]")
        main.delete_chat()
        self.assertFalse(os.path.exists(self.path))

    def test_delete_missing_conversation_is_safe(self):
        with patch("builtins.print") as printer:
            main.delete_chat()
        printer.assert_called_once_with("No saved conversation to delete.")


if __name__ == "__main__":
    unittest.main()
