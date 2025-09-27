import json
import logging
import os
from abc import ABC, abstractmethod
from datetime import datetime

from . import utils

logger = logging.getLogger(__name__)


class Reporter(ABC):
    """Clase base abstracta para todos los generadores de informes."""

    @abstractmethod
    def guardar_informe(self, datos_canal: dict, output_dir: str) -> str:
        """Método abstracto para guardar un informe. Devuelve la ruta del archivo."""
        pass


class MarkdownReporter(Reporter):
    """Genera un informe en formato Markdown."""

    def guardar_informe(self, datos_canal: dict, output_dir: str) -> str:
        nombre_canal = datos_canal["channel_name"]
        videos = datos_canal["videos"]

        nombre_archivo = utils.generar_nombre_informe(nombre_canal, "md")
        ruta_completa = os.path.join(output_dir, nombre_archivo)

        try:
            with open(ruta_completa, "w", encoding="utf-8") as f:
                f.write(f"# Informe de Videos para: {nombre_canal}\n\n")
                f.write(f"Informe generado el: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                f.write(f"Se encontraron {len(videos)} video(s) en la página.\n\n")
                f.write("---\n\n")

                for video in videos:
                    f.write(f"- [{video['title']}]({video['url']})\n")

            logger.info(f"Informe Markdown guardado en: {ruta_completa}")
            return ruta_completa
        except OSError as e:
            raise OSError(
                f"No se pudo escribir el archivo de informe en '{ruta_completa}'. Error: {e}"
            )


class JsonReporter(Reporter):
    """Genera un informe en formato JSON."""

    def guardar_informe(self, datos_canal: dict, output_dir: str) -> str:
        nombre_canal = datos_canal["channel_name"]
        nombre_archivo = utils.generar_nombre_informe(nombre_canal, "json")
        ruta_completa = os.path.join(output_dir, nombre_archivo)

        reporte = {
            "canal": nombre_canal,
            "fecha_informe": datetime.now().isoformat(),
            "total_videos": len(datos_canal["videos"]),
            "videos": datos_canal["videos"],
        }

        try:
            with open(ruta_completa, "w", encoding="utf-8") as f:
                json.dump(reporte, f, ensure_ascii=False, indent=4)

            logger.info(f"Informe JSON guardado en: {ruta_completa}")
            return ruta_completa
        except OSError as e:
            raise OSError(
                f"No se pudo escribir el archivo de informe en '{ruta_completa}'. Error: {e}"
            )


_REPORTER_CLASSES = {
    "md": MarkdownReporter,
    "json": JsonReporter,
}


def get_reporter(formato: str) -> Reporter:
    """Función fábrica que devuelve una instancia del reportero solicitado."""
    reporter_class = _REPORTER_CLASSES.get(formato.lower())
    if not reporter_class:
        raise ValueError(f"Formato de informe no soportado: '{formato}'")
    return reporter_class()
