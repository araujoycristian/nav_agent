import os
import unittest
from typing import Any
from unittest.mock import mock_open, patch

from nav_agent.reporting import JsonReporter, MarkdownReporter, get_reporter

SAMPLE_DATA: dict[str, Any] = {
    "channel_name": "Test Channel",
    "videos": [
        {"title": "Video 1", "url": "http://example.com/1"},
        {"title": "Video 2", "url": "http://example.com/2"},
    ],
}


class TestReporterFactory(unittest.TestCase):
    def test_get_reporter(self) -> None:
        self.assertIsInstance(get_reporter("md"), MarkdownReporter)
        self.assertIsInstance(get_reporter("json"), JsonReporter)

    def test_get_reporter_unsupported(self) -> None:
        with self.assertRaises(ValueError):
            get_reporter("csv")


class TestMarkdownReporter(unittest.TestCase):
    @patch("builtins.open", new_callable=mock_open)
    @patch(
        "nav_agent.reporting.utils.generar_nombre_informe",
        return_value="Test_Channel-2025-09-06.md",
    )
    def test_guardar_informe_md(self, mock_generar_nombre: Any, mock_file: Any) -> None:
        reporter = MarkdownReporter()
        expected_path = os.path.join(".", "Test_Channel-2025-09-06.md")

        path = reporter.guardar_informe(SAMPLE_DATA, output_dir=".")

        mock_file.assert_called_once_with(expected_path, "w", encoding="utf-8")
        handle = mock_file()
        handle.write.assert_any_call("# Informe de Videos para: Test Channel\n\n")
        handle.write.assert_any_call("Se encontraron 2 video(s) en la página.\n\n")
        self.assertEqual(path, expected_path)


class TestJsonReporter(unittest.TestCase):
    @patch("builtins.open", new_callable=mock_open)
    @patch(
        "nav_agent.reporting.utils.generar_nombre_informe",
        return_value="Test_Channel-2025-09-06.json",
    )
    @patch("json.dump")
    def test_guardar_informe_json(
        self, mock_json_dump: Any, mock_generar_nombre: Any, mock_file: Any
    ) -> None:
        reporter = JsonReporter()
        expected_path = os.path.join(".", "Test_Channel-2025-09-06.json")

        path = reporter.guardar_informe(SAMPLE_DATA, output_dir=".")

        mock_file.assert_called_once_with(expected_path, "w", encoding="utf-8")
        self.assertEqual(path, expected_path)
        self.assertTrue(mock_json_dump.called)


if __name__ == "__main__":
    unittest.main()
