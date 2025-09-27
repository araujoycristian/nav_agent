# Guía de Contribución para NavAgent

¡Gracias por tu interés en contribuir a NavAgent! Toda ayuda es bienvenida, desde la corrección de errores hasta la implementación de nuevas funcionalidades.

## Cómo Empezar

### Reporte de Bugs

Si encuentras un error, por favor, [abre un "issue"](https://github.com/ichi/nav_agent/issues) en GitHub. Incluye la siguiente información:

- Pasos detallados para reproducir el error.
- El comportamiento que esperabas y lo que ocurrió en realidad.
- Mensajes de error o logs relevantes.
- La versión del sistema operativo y de Python que estás utilizando.

### Sugerencias de Mejoras

Si tienes una idea para una nueva funcionalidad o una mejora, también puedes [abrir un "issue"](https://github.com/ichi/nav_agent/issues). Describe tu idea con el mayor detalle posible.

## Proceso de Desarrollo

1.  **Haz un Fork y Clona el Repositorio**

    ```bash
    git clone https://github.com/TU_USUARIO/nav_agent.git
    cd nav_agent
    ```

2.  **Configura tu Entorno Virtual**

    ```bash
    # Crea y activa el entorno virtual
    python -m venv .venv
    source .venv/bin/activate
    ```

3.  **Instala las Dependencias**

    El proyecto se instala en modo "editable" para que tus cambios en el código fuente se reflejen inmediatamente. También necesitas instalar las dependencias de desarrollo.

    ```bash
    # Instalar el paquete y sus dependencias principales
    pip install -e .

    # Instalar las herramientas de desarrollo (ruff, black, mypy)
    pip install -r requirements-dev.txt
    ```

4.  **Crea una Nueva Rama**

    Crea una rama descriptiva para tus cambios.

    ```bash
    git checkout -b mi-nueva-funcionalidad
    ```

5.  **Realiza tus Cambios**

    Escribe tu código y los tests correspondientes.

6.  **Verifica la Calidad del Código**

    Antes de hacer un commit, asegúrate de que tu código pasa todas las verificaciones de calidad. Ejecuta estos comandos desde la raíz del proyecto:

    ```bash
    # Formatea el código
    black .

    # Revisa el código en busca de errores y ordena los imports
    ruff check . --fix

    # Verifica los tipos estáticos
    mypy src

    # Ejecuta los tests
    python -m unittest discover tests
    ```

7.  **Haz un Commit y Sube tus Cambios**

    ```bash
    git add .
    git commit -m "feat: Añade mi nueva funcionalidad"
    git push origin mi-nueva-funcionalidad
    ```

8.  **Abre un Pull Request**

    Ve al repositorio de NavAgent en GitHub y abre un Pull Request desde tu rama. Describe tus cambios claramente en la descripción del PR.

¡Gracias de nuevo por tu contribución!
