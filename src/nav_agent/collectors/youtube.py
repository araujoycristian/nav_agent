import logging
import time
from typing import Any

from bs4 import BeautifulSoup, Tag
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

from .base_collector import BaseCollector

logger = logging.getLogger(__name__)


class YouTubeCollector(BaseCollector):
    """Colector para extraer videos de un canal de YouTube."""

    def collect(self, **kwargs: Any) -> dict[str, Any]:
        """
        Extrae videos de una URL de canal usando Selenium.

        Args:
            **kwargs: Debe contener 'channel_url'.
        """
        channel_url: str | None = kwargs.get("channel_url")
        if not channel_url:
            raise ValueError("El argumento 'channel_url' es requerido para YouTubeCollector.")

        logger.info(f"Iniciando extracción con Selenium para: {channel_url}")

        options = Options()
        options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Firefox(options=options)

        videos: list[dict[str, str]] = []
        nombre_canal = "canal_desconocido"
        try:
            driver.get(channel_url)
            # TODO: Reemplazar este sleep con una espera explícita de Selenium (WebDriverWait).
            time.sleep(5)

            try:
                page_title: str = driver.title
                nombre_canal = page_title.split(" - YouTube")[0].strip()
                if not nombre_canal:
                    nombre_canal = "canal_desconocido"
                logger.info(f"Nombre del canal extraído: '{nombre_canal}'")
            except Exception:
                nombre_canal = "canal_desconocido"
                logger.warning("No se pudo determinar el nombre del canal.")

            scrolls = 5
            logger.info(f"Haciendo scroll {scrolls} veces...")
            for _ in range(scrolls):
                driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
                # TODO: Reemplazar este sleep con una espera explícita de Selenium (WebDriverWait).
                time.sleep(2)

            logger.info("Analizando el HTML de la página...")
            soup = BeautifulSoup(driver.page_source, "html.parser")

            for link in soup.find_all("a", {"id": "video-title-link"}):
                if isinstance(link, Tag):
                    video_title = link.get("title")
                    href: Any = link.get("href")
                    if href and isinstance(href, str) and video_title:
                        video_url = "https://www.youtube.com" + href
                        videos.append({"title": str(video_title), "url": video_url})
        finally:
            driver.quit()

        if not videos:
            raise ValueError(f"No se encontró ningún video en la URL: {channel_url}")

        logger.info(f"Se encontraron {len(videos)} videos.")
        return {"channel_name": nombre_canal, "videos": videos}
