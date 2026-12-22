"""Genera la web estática de la aplicación en dist/index.html."""
import html
import os
from datetime import datetime, timezone
from pathlib import Path

from app.quote import calculate_quote

EXAMPLES = [
    (30, "auto", 10000),
    (22, "home", 10000),
    (65, "auto", 20000),
    (45, "home", 15000),
]


def build(output_dir="dist"):
    rows = []
    for age, product, amount in EXAMPLES:
        q = calculate_quote(age, product, amount)
        rows.append(
            f"<tr><td>{age}</td><td>{product}</td><td>{amount:,} €</td>"
            f"<td>{q['basePremium']} €</td><td>{q['ageSurcharge']} €</td>"
            f"<td>{q['productSurcharge']} €</td><td><b>{q['finalPremium']} €</b></td></tr>"
        )

    commit = os.environ.get("GITHUB_SHA", "local")[:7]
    run = os.environ.get("GITHUB_RUN_NUMBER", "-")
    built_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    page = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cotizador de seguros</title>
<style>
  body {{ font-family: system-ui, sans-serif; max-width: 760px;
         margin: 40px auto; padding: 0 16px; color: #1f2933; }}
  table {{ border-collapse: collapse; width: 100%; margin: 16px 0; }}
  th, td {{ border: 1px solid #d0d7de; padding: 8px; text-align: right; }}
  th {{ background: #f3f6f9; }}
  td:nth-child(2), th:nth-child(2) {{ text-align: left; }}
  .info {{ color: #57606a; font-size: 14px; }}
</style>
</head>
<body>
<h1>Cotizador de seguros</h1>
<p>Ejemplos de cotizaciones calculadas por la aplicación en este despliegue.</p>
<table>
<tr><th>Edad</th><th>Producto</th><th>Capital</th><th>Prima base</th>
<th>Recargo edad</th><th>Recargo producto</th><th>Prima final</th></tr>
{''.join(rows)}
</table>
<p class="info">Desplegado por GitHub Actions · ejecución #{html.escape(run)}
· commit {html.escape(commit)} · {built_at}</p>
</body>
</html>
"""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    print(f"Web generada en {out / 'index.html'}")


if __name__ == "__main__":
    build()
