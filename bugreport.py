"""Fehler melden: technische Infos für das Formular in der App.

Gesendet wird vom Formular selbst an den eigenen Server (simon.schnetzer.at/rueckmeldung) – wie ein normales
Webformular, ohne Schlüssel und ohne Formulardienst. Versionen bis 3.3.5 senden noch an Web3Forms (DECISIONS 2.1.2027).
Ist die Adresse leer, blendet die Oberfläche „Fehler melden“ aus.
"""
from __future__ import annotations

import platform
import re

import paths

ENDPOINT = "https://simon.schnetzer.at/rueckmeldung"
LOG_LINES = 150
LOG_CHARS = 6000
# Zeilen ohne Aussagekraft (Seitenabrufe), und persönliche Pfade unkenntlich machen
_NOISE = re.compile(r'"(GET|PATCH) /')
_DIGITS = re.compile(r"\d+(?:[.,]\d+)?")


def system() -> str:
    if paths.IS_MAC:
        name = f"macOS {platform.mac_ver()[0]}"
    elif paths.IS_WIN:
        name = f"Windows {platform.release()} ({platform.version()})"
    else:
        name = f"{platform.system()} {platform.release()}"
    return f"{name}, {platform.machine()}"


def _scrub(text: str) -> str:
    home = str(paths.USER_DIR.home())
    return text.replace(home, "~")


def collapse(lines: list[str]) -> list[str]:
    """Aufeinanderfolgende gleichartige Zeilen (nur Zahlen verschieden) zusammenfassen:
    10× „[edge] 56 Zeichen in 1.05s“ → „[edge] 56 Zeichen in 1.05s  (×10)“ – mehr Platz für Nützliches."""
    out: list[str] = []
    prev_key, count = None, 0
    for line in lines:
        key = _DIGITS.sub("#", line)
        if key == prev_key:
            count += 1
            out[-1] = f"{line}  (×{count})"
        else:
            out.append(line)
            prev_key, count = key, 1
    return out


def log_tail() -> str:
    try:
        lines = paths.LOG_FILE.read_text("utf-8", errors="replace").splitlines()
    except OSError:
        return ""
    keep = collapse([l for l in lines if not _NOISE.search(l)])[-LOG_LINES:]
    return _scrub("\n".join(keep))[-LOG_CHARS:]


def update_log_tail(n: int = 40) -> str:
    """Letzte Zeilen des Update-Helfers (update.log) – nur dort steht, warum ein Update nicht eingespielt wurde."""
    try:
        lines = (paths.DATA_DIR / "update.log").read_text("utf-8", errors="replace").splitlines()
    except OSError:
        return ""
    return _scrub("\n".join(lines[-n:]))[-3000:]


def info() -> dict:
    return {
        "enabled": bool(ENDPOINT),
        "endpoint": ENDPOINT,
        "version": paths.APP_VERSION,
        "system": system(),
        "mode": "Desktop-App" if paths.FROZEN else "Entwicklung",
        "log": log_tail() + (f"\n\n--- update.log ---\n{u}" if (u := update_log_tail()) else ""),
    }
