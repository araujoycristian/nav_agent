# Arquitectura de NavAgent

Este documento describe la arquitectura interna de `NavAgent`, sus principales componentes y las decisiones de diseño detrás de su estructura modular. El objetivo es proporcionar una guía clara para futuros desarrolladores que necesiten extender o mantener el código.

---

## Conceptos Fundamentales

La arquitectura de `NavAgent` se basa en dos patrones de diseño principales:

1.  **Separación de Responsabilidades (SoC)**: La lógica de recolección de datos está completamente separada de la lógica de ejecución de acciones. Esto se logra a través de los `Collectors` y `Actors`.
2.  **Inversión de Control (IoC) y Registro Dinámico**: En lugar de que el código principal conozca cada colector y actor de forma estática, estos se "registran" en diccionarios en `main.py`. Esto permite añadir nuevas funcionalidades sin modificar el flujo principal de la aplicación.

### 1. `BaseCollector` y `Collectors`

- **`BaseCollector` (`src/nav_agent/collectors/base_collector.py`)**: Es una clase base abstracta que define la interfaz que todos los colectores deben seguir. Actualmente, solo define un método `collect` que debe ser implementado por las clases hijas.

- **Implementaciones de `Collector` (ej. `YouTubeCollector`)**: Cada colector es una clase que hereda de `BaseCollector` y se especializa en extraer datos de una fuente concreta. Por ejemplo, `YouTubeCollector` utiliza Selenium y BeautifulSoup para obtener la lista de videos de un canal de YouTube.

#### Cómo Añadir un Nuevo `Collector`

1.  **Crea el archivo**: Añade un nuevo archivo Python en `src/nav_agent/collectors/` (ej. `blog_collector.py`).
2.  **Define la clase**: Crea una clase que herede de `BaseCollector`.
    ```python
    from .base_collector import BaseCollector

    class BlogCollector(BaseCollector):
        def collect(self, **kwargs) -> dict:
            blog_url = kwargs.get("blog_url")
            if not blog_url:
                raise ValueError("El argumento 'blog_url' es requerido.")
            
            # Lógica para extraer posts de un blog...
            posts = [{"title": "Post 1", "url": f"{blog_url}/post1"}]
            return {"blog_name": "Mi Blog", "posts": posts}
    ```
3.  **Regístralo en `main.py`**: Importa tu nueva clase y añádela al diccionario `COLLECTORS`.
    ```python
    # En src/nav_agent/main.py
    from .collectors.youtube import YouTubeCollector
    from .collectors.blog_collector import BlogCollector # <-- Importa tu colector

    COLLECTORS = {
        "youtube": YouTubeCollector,
        "blog": BlogCollector, # <-- Añade tu colector
    }
    ```
4.  **Añade los argumentos a la CLI**: Modifica `main.py` para que el subcomando `collect` acepte los argumentos que tu nuevo colector necesita.

### 2. `BaseActor` y `Actors`

- **`BaseActor` (`src/nav_agent/actors/base_actor.py`)**: Al igual que `BaseCollector`, es una clase base abstracta que define una interfaz común para todos los actores. Define un método `execute`.

- **Implementaciones de `Actor` (ej. `GuiAutofillActor`)**: Un actor toma un conjunto de datos (generalmente de un archivo generado por un colector) y realiza una acción. `GuiAutofillActor`, por ejemplo, lee un archivo JSON y simula la escritura de los links en la ventana que tenga el foco.

#### Cómo Añadir un Nuevo `Actor`

1.  **Crea el archivo**: Añade un nuevo archivo en `src/nav_agent/actors/` (ej. `email_notifier.py`).
2.  **Define la clase**: Crea una clase que herede de `BaseActor`.
    ```python
    from .base_actor import BaseActor

    class EmailNotifierActor(BaseActor):
        def execute(self, **kwargs):
            input_file = kwargs.get("input_file")
            # Lógica para leer el archivo y enviar un email...
            print(f"Enviando notificaciones por email con datos de {input_file}")
    ```
3.  **Regístralo en `main.py`**: Importa y añade tu nuevo actor al diccionario `ACTORS`.
    ```python
    # En src/nav_agent/main.py
    from .actors.gui_autofill import GuiAutofillActor
    from .actors.email_notifier import EmailNotifierActor # <-- Importa tu actor

    ACTORS = {
        "gui_autofill": GuiAutofillActor,
        "email_notify": EmailNotifierActor, # <-- Añade tu actor
    }
    ```
4.  **Añade los argumentos a la CLI**: Si tu actor necesita argumentos específicos, añádelos al subcomando `execute` en `main.py`.

---

## Flujo de Datos y Orquestación

El archivo `main.py` actúa como el orquestador principal:

1.  **Parsing de Argumentos**: `argparse` se utiliza para definir y leer los comandos de la CLI (`collect`, `execute`) y sus argumentos.
2.  **Selección Dinámica**: Basado en el subcomando, el orquestador busca la clase correspondiente en los diccionarios `COLLECTORS` o `ACTORS`.
3.  **Instanciación y Ejecución**: Se crea una instancia de la clase seleccionada y se llama a su método (`collect` o `execute`), pasándole los argumentos necesarios.
4.  **Manejo de Informes**: Para el comando `collect`, `main.py` también utiliza `reporting.py` para guardar los datos recolectados en el formato especificado (`json` o `md`).

Este diseño facilita la expansión del sistema sin alterar la lógica central, promoviendo un código más limpio y mantenible.
