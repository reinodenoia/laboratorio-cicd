# Cotizador de seguros – Pipeline CI/CD con GitHub Actions

Aplicación sencilla en Python que calcula cotizaciones de seguros (auto y hogar) y se publica como web estática en GitHub Pages.

## Estructura

| Ruta | Contenido |
| --- | --- |
| `app/quote.py` | Lógica de negocio: validación y cálculo de la cotización |
| `build.py` | Genera la web `dist/index.html` con ejemplos de cotizaciones |
| `tests/` | Tests con pytest |
| `requirements-dev.txt` | Dependencias con versión fija |
| `.github/actions/setup-python-env/` | Acción reutilizable que prepara Python y las dependencias |
| `.github/workflows/ci-cd.yml` | Pipeline: build → test → deploy |

## Ejecutar en local

```bash
pip install -r requirements-dev.txt
flake8 .
pytest -v
python build.py   # genera dist/index.html
```

## Pipeline

Se ejecuta en cada `push` a `main` (y manualmente con *Run workflow*):

1. **Build:** instala dependencias, revisa el estilo con flake8 y genera la web.
2. **Test:** ejecuta los tests con pytest y guarda el informe.
3. **Deploy:** si build y test pasan, publica la web en GitHub Pages.
