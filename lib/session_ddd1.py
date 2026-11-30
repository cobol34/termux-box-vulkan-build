# Termux-Box (v3.9.2) — Portable Workspace Helper (build ddd1c769)
import json
import os
import platform

APP_METADATA = {
    "name": "Termux-Box",
    "version": "v3.9.2",
    "build_id": "ddd1c769",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
