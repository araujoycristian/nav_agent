# NavAgent: Agente de Navegación y Automatización Web

[![CI/CD Status](https://github.com/ichi/nav_agent/actions/workflows/ci.yml/badge.svg)](https://github.com/ichi/nav_agent/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

`NavAgent` es una herramienta de línea de comandos (CLI) diseñada para automatizar la recolección de datos de fuentes web y ejecutar acciones con ellos. Su arquitectura modular, basada en **Collectors** y **Actors**, permite extender fácilmente sus capacidades para interactuar con diferentes sitios y realizar diversas tareas de automatización.

Este proyecto ha evolucionado desde un simple scraper a una plataforma flexible para la automatización de tareas web.

---

## Arquitectura

El núcleo de `NavAgent` se compone de dos conceptos principales:

- **Collectors (Recolectores)**: Módulos responsables de extraer datos de una fuente específica (ej. un canal de YouTube, un blog, una API). Cada colector implementa la lógica necesaria para obtener la información y devolverla en un formato estructurado.

- **Actors (Actores)**: Módulos que toman los datos recolectados y realizan acciones con ellos (ej. rellenar un formulario, interactuar con una GUI, enviar notificaciones). Los actores son los "ejecutores" de la automatización.

Esta separación de responsabilidades permite combinar diferentes colectores con distintos actores, creando flujos de trabajo de automatización flexibles.

---

## Guía de Uso

### 1. Instalación

Para utilizar `NavAgent`, sigue estos pasos para configurar el entorno y las dependencias.

**a. Prerrequisitos:**
- Un navegador web como **Firefox**.
- El **WebDriver** correspondiente. Para Firefox, es `geckodriver`. En Arch Linux, se puede instalar con `sudo pacman -S geckodriver`.

**b. Configuración del Proyecto:**

Desde la raíz del proyecto, crea y activa un entorno virtual:

```bash
# Crea el entorno virtual (si no existe)
python -m venv .venv

# Activa el entorno virtual
source .venv/bin/activate
```

**c. Instala el paquete en modo editable:**

El proyecto utiliza `setup.py` para gestionar la instalación. El modo editable (`-e`) hace que los comandos de la CLI estén disponibles en todo el entorno y que los cambios en el código se reflejen inmediatamente.

```bash
pip install -e .
```

### 2. Uso de la CLI

Una vez instalado, puedes usar el comando `nav-agent` directamente desde tu terminal.

**Sintaxis general:**

```bash
nav-agent <comando> <subcomando> [opciones]
```

#### Comando `collect`

Utiliza el comando `collect` para recolectar datos de una fuente.

**Ejemplo (recolectar videos de YouTube):**

```bash
nav-agent collect youtube --channel-url "https://www.youtube.com/@midulive/videos" --output-dir data --format json
```

- `youtube`: Es el nombre del colector a utilizar.
- `--channel-url`: Argumento específico del colector de YouTube.
- `--output-dir`: Directorio donde se guardará el informe.
- `--format`: Formato del informe (`json` o `md`).

#### Comando `execute`

Utiliza el comando `execute` para realizar una acción con los datos recolectados.

**Ejemplo (rellenar un formulario con los links de un archivo JSON):**

```bash
nav-agent execute gui_autofill --input-file data/midulive-2025-09-06.json --limit 5
```

- `gui_autofill`: Es el nombre del actor a utilizar.
- `--input-file`: El archivo de datos que el actor utilizará.
- `--limit`: Limita el número de items a procesar.

**¡IMPORTANTE!** El actor `gui_autofill` simula la escritura del teclado. Después de ejecutar el comando, tendrás unos segundos para cambiar a la ventana donde quieres que se escriban los datos.

---

## Documentación Técnica (para Desarrolladores)

### 1. Estructura del Proyecto

```
/
├── src/
│   └── nav_agent/          # Paquete principal de la aplicación
│       ├── main.py         # Lógica de la CLI (argparse) y orquestación
│       ├── reporting.py    # Lógica para generar informes
│       ├── utils.py        # Funciones de ayuda
│       ├── collectors/     # Módulos de recolección de datos
│       │   ├── base_collector.py
│       │   └── youtube.py
│       └── actors/         # Módulos de ejecución de acciones
│           ├── base_actor.py
│           └── gui_autofill.py
├── tests/                  # Tests unitarios
├── setup.py                # Define la instalación del paquete y dependencias
└── README.md               # Este archivo
```

### 2. Ejecución de Tests

```bash
python -m unittest discover tests
```

### 3. Cómo Extender `NavAgent`

Para añadir nuevas funcionalidades, puedes crear tus propios `Collectors` o `Actors`.

- **Para crear un nuevo Collector:**
  1. Crea un nuevo archivo en `src/nav_agent/collectors/`.
  2. Define una clase que herede de `BaseCollector`.
  3. Implementa el método `collect`.
  4. Registra tu nuevo colector en el diccionario `COLLECTORS` en `src/nav_agent/main.py`.

- **Para crear un nuevo Actor:**
  1. Crea un nuevo archivo en `src/nav_agent/actors/`.
  2. Define una clase que herede de `BaseActor`.
  3. Implementa el método `execute`.
  4. Registra tu nuevo actor en el diccionario `ACTORS` en `src/nav_agent/main.py`.

---

## Contribuciones

¡Las contribuciones son bienvenidas! Si quieres mejorar NavAgent, por favor lee nuestra [guía de contribución](CONTRIBUTING.md) para empezar.

---

## Licencia

Este proyecto se distribuye bajo la Licencia MIT. Puedes ver la licencia completa en el archivo [LICENSE](LICENSE).
