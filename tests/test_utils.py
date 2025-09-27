import unittest
from datetime import datetime
from unittest.mock import MagicMock, mock_open, patch

from nav_agent import utils


class TestUtils(unittest.TestCase):
    def test_sanitizar_nombre_archivo(self) -> None:
        self.assertEqual(utils.sanitizar_nombre_archivo("Canal de Prueba"), "Canal_de_Prueba")
        self.assertEqual(utils.sanitizar_nombre_archivo("Canal-Con-Guion"), "Canal-Con-Guion")
        self.assertEqual(
            utils.sanitizar_nombre_archivo("Canal*Con&Caracteres"),
            "Canal_Con_Caracteres",
        )
        self.assertEqual(utils.sanitizar_nombre_archivo("canal_ya_limpio"), "canal_ya_limpio")

    @patch("nav_agent.utils.datetime")
    def test_generar_nombre_informe(self, mock_datetime: MagicMock) -> None:
        # Configuramos el mock para que datetime.now() devuelva una fecha fija
        mock_datetime.now.return_value = datetime(2025, 9, 6)

        # Probamos con extensión md
        esperado_md = "Canal_de_Prueba-2025-09-06.md"
        resultado_md = utils.generar_nombre_informe("Canal de Prueba", "md")
        self.assertEqual(resultado_md, esperado_md)

        # Probamos con extensión json
        esperado_json = "Otro_Canal-2025-09-06.json"
        resultado_json = utils.generar_nombre_informe("Otro Canal", "json")
        self.assertEqual(resultado_json, esperado_json)

    @patch("builtins.open", new_callable=mock_open, read_data="key: value")
    @patch("os.path.exists", return_value=True)
    def test_load_config_exists(self, mock_exists: MagicMock, mock_file: MagicMock) -> None:
        config = utils.load_config()
        self.assertEqual(config, {"key": "value"})
        mock_exists.assert_called_once_with("config.yaml")
        mock_file.assert_called_once_with("config.yaml")

    @patch("os.path.exists", return_value=False)
    def test_load_config_not_exists(self, mock_exists: MagicMock) -> None:
        config = utils.load_config()
        self.assertEqual(config, {})
        mock_exists.assert_called_once_with("config.yaml")

    @patch("builtins.open", new_callable=mock_open, read_data="- key: value\n  - invalid_yaml")
    @patch("os.path.exists", return_value=True)
    def test_load_config_yaml_error(self, mock_exists: MagicMock, mock_file: MagicMock) -> None:
        config = utils.load_config()
        self.assertEqual(config, {})
