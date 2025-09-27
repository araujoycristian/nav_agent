import json
import logging
import time
from typing import Any

import pyautogui

from .base_actor import BaseActor

logger = logging.getLogger(__name__)


class GuiAutofillActor(BaseActor):
    """Actor que automatiza la inserción de links en una GUI."""

    def execute(self, **kwargs: Any) -> None:
        """
        Ejecuta el proceso de automatización de tipeo.

        Args:
            **kwargs: Debe contener 'input_file', y opcionalmente 'limit' y 'delay'.
        """
        json_file: str | None = kwargs.get("input_file")
        limit: int | None = kwargs.get("limit")
        delay: int = kwargs.get("delay", 5)

        if not json_file:
            raise ValueError("El argumento 'input_file' es requerido para GuiAutofillActor.")

        # --- 1. Cargar datos ---
        try:
            with open(json_file, encoding="utf-8") as f:
                data = json.load(f)
            videos: list[dict[str, str]] = data.get("videos", [])
            if not videos:
                logger.error(f"No se encontraron videos en el archivo '{json_file}'.")
                return
        except FileNotFoundError:
            logger.error(f"No se encontró el archivo '{json_file}'.")
            return
        except json.JSONDecodeError:
            logger.error(f"El archivo '{json_file}' no es un JSON válido.")
            return

        # --- 2. Aplicar límite ---
        links_a_procesar = videos[:limit] if limit else videos
        logger.info(f"Se procesarán {len(links_a_procesar)} de {len(videos)} videos encontrados.")

        # --- 3. Cuenta atrás ---
        logger.info("LA AUTOMATIZACIÓN COMENZARÁ EN...")
        for i in range(delay, 0, -1):
            print(f"{i}...", end="", flush=True)
            time.sleep(1)
        print("¡YA!")

        # --- 4. Bucle de automatización ---
        # TODO: Esta secuencia de automatización debería ser configurable en lugar de hardcodeada.
        for i, video in enumerate(links_a_procesar):
            link = video["url"]
            logger.info(f"Procesando link {i+1}/{len(links_a_procesar)}: {link}")

            pyautogui.press("space")
            time.sleep(0.5)
            pyautogui.press("tab", presses=6, interval=0.1)
            time.sleep(0.2)
            pyautogui.press("enter")
            time.sleep(0.5)
            pyautogui.press("tab", presses=2, interval=0.1)
            time.sleep(0.2)
            pyautogui.write(link, interval=0.02)
            pyautogui.press("tab", presses=2, interval=0.1)
            time.sleep(0.2)
            pyautogui.press("enter")
            logger.info("Link insertado. Esperando 1 segundo...")
            time.sleep(1)

        logger.info("--- Proceso de automatización completado ---")
