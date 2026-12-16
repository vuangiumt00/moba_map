#!/usr/bin/env python3
"""Colab bootstrap for moba_map. Run from a Colab notebook after Drive + Secret setup."""
from __future__ import annotations
import os, pathlib, runpy, subprocess, sys, urllib.request

OWNER = "vuangiumt00"
REPO = "moba_map"
BRANCH = "main"
ROOT = pathlib.Path("/content")
WORKER = ROOT / "moba_map_worker.py"
WORKER_URL = f"https://raw.githubusercontent.com/{OWNER}/{REPO}/{BRANCH}/controller/worker.py"
DEFAULT_DRIVE = pathlib.Path("/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so")

def main():
    if not os.environ.get("GITHUB_TOKEN"):
        raise SystemExit("GITHUB_TOKEN missing. Add it to Colab Secrets and rerun START.")
    if not pathlib.Path("/content/drive/MyDrive").exists():
        raise SystemExit("Google Drive is not mounted. Run drive.mount('/content/drive') first.")
    if not DEFAULT_DRIVE.is_file() and not os.environ.get("LQ_SO_PATH"):
        print(f"[bootstrap] WARNING: default ELF not found: {DEFAULT_DRIVE}")
        print("[bootstrap] Worker will start, but ELF jobs need file_path or LQ_SO_PATH.")
    print("[bootstrap] downloading current worker from GitHub...")
    tmp = WORKER.with_suffix(".py.tmp")
    urllib.request.urlretrieve(WORKER_URL, tmp)
    if tmp.stat().st_size < 1000:
        raise RuntimeError("Downloaded worker is unexpectedly small.")
    tmp.replace(WORKER)
    compile(WORKER.read_text(encoding="utf-8"), str(WORKER), "exec")
    print(f"[bootstrap] worker ready: {WORKER} ({WORKER.stat().st_size:,} bytes)")
    print(f"[bootstrap] Drive checkpoint: /content/drive/MyDrive/LQ_ANALYSIS/WORK/MOBA_MAP_STATE")
    runpy.run_path(str(WORKER), run_name="__main__")

if __name__ == "__main__":
    main()
