#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera el CV en PDF (accesible, etiquetado) a partir de index.html usando
Chrome/Edge en modo headless. Uso:

    uv run build.py            # genera el PDF
    uv run build.py --open     # genera y abre el PDF

No requiere dependencias de Python: sólo un navegador Chromium instalado.
"""
import os
import sys
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HTML = ROOT / "index.html"
OUT = ROOT / "CV_Miguel_Angel_Insfran_2026.pdf"

CHROME_CANDIDATES = [
    os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
    os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
    os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"),
    shutil.which("chrome") or "",
    shutil.which("chromium") or "",
    shutil.which("msedge") or "",
]


def find_browser() -> str:
    for c in CHROME_CANDIDATES:
        if c and Path(c).exists():
            return c
    sys.exit("No se encontró Chrome ni Edge. Instalá uno de los dos.")


def build() -> None:
    browser = find_browser()
    url = HTML.as_uri()
    if OUT.exists():
        OUT.unlink()  # arranca limpio: así no confundimos un PDF viejo con éxito
    # Perfil temporal aislado: evita "engancharse" a un Chrome ya abierto
    # (que sirve caché o no renderiza). Imprescindible si usás Chrome a diario.
    profile = tempfile.mkdtemp(prefix="cv-chrome-")
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--user-data-dir={profile}",   # perfil limpio y propio
        "--no-first-run",               # sin asistente de 1er arranque (si no, no renderiza)
        "--no-default-browser-check",
        "--disable-extensions",
        "--no-pdf-header-footer",
        "--export-tagged-pdf",          # PDF etiquetado / accesible (PDF-UA)
        "--generate-pdf-document-outline",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=10000",  # da tiempo a cargar fuentes/imagen
        f"--print-to-pdf={OUT}",
        url,
    ]
    print(f"Navegador: {browser}")
    print(f"Render:    {HTML.name}  ->  {OUT.name}")
    try:
        res = subprocess.run(cmd, capture_output=True, text=True)
        # Chrome headless suele devolver el control ANTES de terminar de escribir
        # el PDF (el padre sale, los hijos siguen). Esperamos a que aparezca el
        # archivo antes de limpiar el perfil (si lo borramos, matamos el render).
        deadline = time.time() + 20
        while time.time() < deadline:
            if OUT.exists() and OUT.stat().st_size > 0:
                break
            time.sleep(0.4)
    finally:
        shutil.rmtree(profile, ignore_errors=True)

    if not (OUT.exists() and OUT.stat().st_size > 0):
        print(res.stdout)
        print(res.stderr)
        sys.exit(f"Falló la generación (código {res.returncode}).")
    print(f"[OK] PDF generado: {OUT}  ({OUT.stat().st_size // 1024} KB)")

    if "--open" in sys.argv:
        os.startfile(OUT)  # noqa: type (Windows)


if __name__ == "__main__":
    build()
