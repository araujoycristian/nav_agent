import argparse
import logging
import sys

from . import reporting
from .actors.gui_autofill import GuiAutofillActor
from .collectors.youtube import YouTubeCollector

# --- Fábricas dinámicas para Collectors y Actors ---
# Estos diccionarios nos permitirán añadir nuevos módulos fácilmente.
from .utils import load_config

COLLECTORS = {
    "youtube": YouTubeCollector,
}

ACTORS = {
    "gui_autofill": GuiAutofillActor,
}


logger = logging.getLogger(__name__)


def setup_logging() -> None:
    """Configura el logging básico para la aplicación."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        stream=sys.stdout,
    )


def main() -> None:
    """Punto de entrada principal para la aplicación CLI con subcomandos."""
    setup_logging()
    config = load_config()

    parser = argparse.ArgumentParser(
        description="NavAgent: Un agente de navegación y automatización web.",
        epilog="Ejemplo: nav-agent collect youtube <url> | nav-agent execute gui_autofill <file>",
    )
    subparsers = parser.add_subparsers(dest="command", required=True, help="Comando a ejecutar")

    # --- Subcomando: collect ---
    cfg_collect = config.get("collect", {})
    cfg_collectors = config.get("collectors", {})

    parser_collect = subparsers.add_parser("collect", help="Recolectar datos de una fuente.")
    parser_collect.add_argument(
        "collector", choices=COLLECTORS.keys(), help="El tipo de colector a usar."
    )
    parser_collect.add_argument(
        "--channel-url",
        required=False,  # Ya no es requerido, puede venir de config.yaml
        default=cfg_collectors.get("youtube", {}).get("channel_url"),
        help="URL del canal de YouTube.",
    )
    parser_collect.add_argument(
        "--output-dir",
        default=cfg_collect.get("output_dir", "data"),
        help="Directorio de salida para el informe.",
    )
    parser_collect.add_argument(
        "--format",
        choices=["json", "md"],
        default=cfg_collect.get("format", "json"),
        help="Formato del informe.",
    )

    # --- Subcomando: execute ---
    cfg_execute = config.get("execute", {})
    cfg_actors = config.get("actors", {})

    parser_execute = subparsers.add_parser("execute", help="Ejecutar una acción con datos.")
    parser_execute.add_argument("actor", choices=ACTORS.keys(), help="El tipo de actor a usar.")
    parser_execute.add_argument(
        "--input-file", required=True, help="Archivo de datos de entrada (ej. JSON)."
    )
    parser_execute.add_argument(
        "--limit",
        type=int,
        default=cfg_actors.get("gui_autofill", {}).get("limit"),
        help="Limitar el número de items a procesar.",
    )
    parser_execute.add_argument(
        "--delay",
        type=int,
        default=cfg_execute.get("delay", 5),
        help="Segundos de espera antes de iniciar.",
    )

    args = parser.parse_args()

    try:
        if args.command == "collect":
            # Validar que channel_url exista, ya sea por CLI o config
            if args.collector == "youtube" and not args.channel_url:
                raise ValueError(
                    "El argumento --channel-url es requerido para el colector de YouTube."
                )

            collector_class = COLLECTORS[args.collector]
            collector_instance = collector_class()

            logger.info(f"Ejecutando colector: {args.collector}")
            datos = collector_instance.collect(channel_url=args.channel_url)

            reporter_instance = reporting.get_reporter(args.format)
            ruta_informe = reporter_instance.guardar_informe(datos, args.output_dir)
            logger.info(f"¡Éxito! Informe guardado en: {ruta_informe}")

        elif args.command == "execute":
            actor_class = ACTORS[args.actor]
            actor_instance = actor_class()

            logger.info(f"Ejecutando actor: {args.actor}")
            actor_instance.execute(input_file=args.input_file, limit=args.limit, delay=args.delay)
            logger.info("¡Éxito! El actor ha finalizado su ejecución.")

    except Exception as e:
        logger.error(f"Ocurrió un error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
