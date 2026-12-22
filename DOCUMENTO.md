# Pipeline CI/CD con GitHub Actions

## Descripción del flujo

El repositorio contiene un cotizador de seguros en Python (`app/quote.py`), sus tests (`tests/`) y un script que genera una web estática con ejemplos de cotizaciones (`build.py`). El workflow `.github/workflows/ci-cd.yml` se ejecuta automáticamente en cada `push` a `main`, y también se puede lanzar a mano con *Run workflow*.

Las tres etapas van encadenadas: **build → test → deploy**. Cada una espera a que termine la anterior (`needs`), y si una falla, las siguientes no se ejecutan. Así nunca se despliega código que no compila o que no pasa los tests.

## Explicación de cada etapa

**Build.** Descarga el código, prepara Python e instala las dependencias, revisa el estilo del código con flake8 y genera la web en `dist/index.html`. La web se guarda como artefacto para que la etapa de deploy publique exactamente lo que se construyó.

**Test.** Vuelve a preparar el entorno y ejecuta los 10 tests con pytest (cálculo de la prima, recargos por edad y producto, y validación de datos). Guarda el informe de resultados (`junit.xml`) como artefacto, aunque algún test falle, para poder revisarlo.

**Deploy.** Solo se ejecuta si build y test han ido bien y la rama es `main`. Publica el artefacto de la web en GitHub Pages. La página muestra el número de ejecución y el commit desplegado, así que se puede comprobar qué versión está publicada.

## Principios DevOps aplicados

- **Automatización completa:** del `push` a la web publicada sin pasos manuales.
- **Separación de etapas:** tres jobs independientes, con dependencias explícitas.
- **Pasos reutilizables:** la preparación del entorno es una acción propia (`.github/actions/setup-python-env`) que usan build y test.
- **Logs claros:** cada paso tiene un nombre descriptivo y pytest se ejecuta en modo detallado (`-v`).
- **Ejecución reproducible:** versión fija de Python (3.12), del sistema (`ubuntu-24.04`) y de las dependencias (`requirements-dev.txt`).
