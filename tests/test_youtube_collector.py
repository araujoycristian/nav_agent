import unittest
from typing import Any
from unittest.mock import MagicMock, patch

from nav_agent.collectors.youtube import YouTubeCollector

# HTML de ejemplo que simula el código fuente de la página de videos de un canal
MOCK_PAGE_SOURCE = """
<html>
    <body>
        <a id="video-title-link" href="/watch?v=123" title="Video de Prueba 1">Video 1</a>
        <a id="video-title-link" href="/watch?v=456" title="Video de Prueba 2">Video 2</a>
        <a id="otro-enlace" href="/ignored">Enlace ignorado</a>
    </body>
</html>
"""


class TestYouTubeCollector(unittest.TestCase):
    @patch("nav_agent.collectors.youtube.webdriver.Firefox")
    def test_collect_success(self, MockFirefox: Any) -> None:
        # --- Configuración del Mock ---
        mock_driver = MagicMock()
        mock_driver.title = "Canal de Prueba - YouTube"
        mock_driver.page_source = MOCK_PAGE_SOURCE
        MockFirefox.return_value = mock_driver

        # --- Ejecución ---
        collector = YouTubeCollector()
        resultado = collector.collect(channel_url="http://fake-youtube-url.com/videos")

        # --- Verificaciones ---
        mock_driver.get.assert_called_once_with("http://fake-youtube-url.com/videos")
        self.assertTrue(mock_driver.execute_script.called)
        mock_driver.quit.assert_called_once()

        self.assertEqual(resultado["channel_name"], "Canal de Prueba")
        self.assertEqual(len(resultado["videos"]), 2)
        self.assertEqual(resultado["videos"][0]["title"], "Video de Prueba 1")
        self.assertEqual(resultado["videos"][0]["url"], "https://www.youtube.com/watch?v=123")

    @patch("nav_agent.collectors.youtube.webdriver.Firefox")
    def test_collect_no_videos_found(self, MockFirefox: Any) -> None:
        mock_driver = MagicMock()
        mock_driver.title = "Canal Vacío - YouTube"
        mock_driver.page_source = "<html><body><h1>Sin videos</h1></body></html>"
        MockFirefox.return_value = mock_driver

        collector = YouTubeCollector()
        with self.assertRaisesRegex(ValueError, "No se encontró ningún video"):
            collector.collect(channel_url="http://fake-youtube-url.com/videos")

    def test_collect_missing_url(self) -> None:
        collector = YouTubeCollector()
        with self.assertRaisesRegex(ValueError, "El argumento 'channel_url' es requerido"):
            collector.collect()  # No se pasa la URL


if __name__ == "__main__":
    unittest.main()
