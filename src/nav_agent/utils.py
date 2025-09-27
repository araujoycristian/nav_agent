import os
import re
from datetime import datetime

import yaml


def load_config() -> dict:
    """Carga el archivo de configuración config.yaml si existe."""
    config_path = "config.yaml"
    if os.path.exists(config_path):
        with open(config_path) as f:
            try:
                return yaml.safe_load(f) or {}
            except yaml.YAMLError:
                return {}
    return {}


def sanitizar_nombre_archivo(nombre: str) -> str:
    """Limpia un string para que sea un nombre de archivo válido."""
    # Quita caracteres no alfanuméricos, excepto guiones y underscores
    nombre = re.sub(r"[^\w\-_]", "_", nombre)
    return nombre


def generar_nombre_informe(nombre_canal: str, extension: str) -> str:
    """Genera un nombre de archivo estandarizado con el nombre del canal y la fecha."""
    nombre_sanitizado = sanitizar_nombre_archivo(nombre_canal)
    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    return f"{nombre_sanitizado}-{fecha_actual}.{extension}"
