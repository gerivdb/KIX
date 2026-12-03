#!/usr/bin/env python3
"""
start_gateway_if_needed.py — Gardien du port 9000 (GATEWAY-MANAGER).

Vérifie si le Gateway-MANAGER écoute sur 127.0.0.1:9000.
Si le port est fermé, lance le serveur uvicorn du Gateway en mode
invisible (CREATE_NO_WINDOW) sans intervention humaine.

Conformité :
  - Explicit Path Compliance : chemins absolus pour toutes les cibles.
  - Shell-Only : stdlib uniquement, pas de pwsh interactif.
  - Win32 Hidden Window : CREATE_NO_WINDOW obligatoire.
  - BDCP : lecture seule sur le port, pas d'ouverture de clapet.
"""
import socket
import subprocess
import sys
import time
from pathlib import Path
from typing import Optional

# --- Chemins absolus (Explicit Path Compliance) ---
GATEWAY_SRC_DIR = Path(r"D:\DO\WEB\TOOLS\L1-INFRA\GATEWAY-MANAGER\src")
GATEWAY_HOST = "127.0.0.1"
GATEWAY_PORT = 9000
GATEWAY_HEALTH_URL = f"http://{GATEWAY_HOST}:{GATEWAY_PORT}/health"

# --- Création du processus invisible (Win32 Hidden Window) ---
# https://learn.microsoft.com/fr-fr/windows/win32/procthread/process-creation-flags
CREATE_NO_WINDOW = 0x08000000


def _port_is_open(host: str, port: int, timeout_s: float = 1.0) -> bool:
    """Vérifie si un port TCP est ouvert sur l'hôte cible."""
    try:
        with socket.create_connection((host, port), timeout=timeout_s):
            return True
    except (ConnectionRefusedError, OSError, TimeoutError):
        return False


def _http_health_ok(host: str, port: int, timeout_s: float = 2.0) -> bool:
    """Vérifie l'endpoint /health du Gateway si le port est ouvert."""
    import urllib.request
    import urllib.error

    url = f"http://{host}:{port}/health"
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            return resp.status == 200
    except (urllib.error.URLError, OSError, TimeoutError):
        return False


def start_gateway() -> Optional[subprocess.Popen]:
    """Lance le Gateway-MANAGER en mode invisible si nécessaire.

    Retourne l'objet Popen si le processus a été lancé, None sinon.
    """
    if _port_is_open(GATEWAY_HOST, GATEWAY_PORT):
        if _http_health_ok(GATEWAY_HOST, GATEWAY_PORT):
            print(f"[OK] Gateway déjà actif sur {GATEWAY_HOST}:{GATEWAY_PORT}")
            return None
        print(f"[WARN] Port {GATEWAY_PORT} ouvert mais /health non répondant")
        return None

    print(f"[START] Lancement du Gateway-MANAGER sur {GATEWAY_HOST}:{GATEWAY_PORT}...")
    print(f"[DIR]   {GATEWAY_SRC_DIR}")

    env = dict(__import__("os").environ)
    env["GATEWAY_PORT"] = str(GATEWAY_PORT)
    env["PYTHONPATH"] = str(GATEWAY_SRC_DIR)

    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "gateway_manager.server:app",
            "--host",
            GATEWAY_HOST,
            "--port",
            str(GATEWAY_PORT),
        ],
        cwd=str(GATEWAY_SRC_DIR),
        env=env,
        creationflags=CREATE_NO_WINDOW,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    # Attendre que le Gateway soit prêt (max 15 s)
    deadline = time.time() + 15
    while time.time() < deadline:
        if _http_health_ok(GATEWAY_HOST, GATEWAY_PORT):
            print(f"[OK] Gateway-MANAGER actif et répondant sur {GATEWAY_HOST}:{GATEWAY_PORT}")
            return proc
        time.sleep(0.5)

    print(f"[WARN] Gateway lancé mais non répondant après 15 s (PID={proc.pid})")
    return proc


if __name__ == "__main__":
    proc = start_gateway()
    if proc is None:
        sys.exit(0)  # Déjà actif
    elif proc is not None:
        sys.exit(0)  # Lancé avec succès
    else:
        sys.exit(1)  # Échec
