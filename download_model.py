"""Download quantized TinyASR model packs from Hugging Face (TelegramMessenger/TinyASR)."""

from __future__ import annotations

import argparse
import os
import sys
import urllib.request
from pathlib import Path

HF_BASE = "https://huggingface.co/TelegramMessenger/TinyASR/resolve/main/models"
MODELS_DIR = Path(__file__).resolve().parent / "models"

POPULAR_PACKS = {
    "en-ru-uk.tzf.gz": "English, Russian, Ukrainian (33.4 MiB)",
    "en-es-it-pt.tzf.gz": "Spanish, Italian, Portuguese (32.2 MiB)",
    "fr-de.tzf.gz": "French, German (32.3 MiB)",
    "hi-mr-ur.tzf.gz": "Hindi, Marathi, Urdu (31.8 MiB)",
    "gu-bn-pa-si-or-as.tzf.gz": "Gujarati, Bengali, Punjabi, Sinhala, Odia, Assamese (38.3 MiB)",
    "ta-te-kn-ml.tzf.gz": "Tamil, Telugu, Kannada, Malayalam (37.0 MiB)",
    "ar.tzf.gz": "Arabic + 11 dialects (31.3 MiB)",
    "zh.tzf.gz": "Chinese Simplified & Traditional (37.2 MiB)",
    "ja.tzf.gz": "Japanese (37.0 MiB)",
    "ko.tzf.gz": "Korean (36.0 MiB)",
}


def download_file(filename: str) -> None:
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    if not filename.endswith(".gz") and not filename.endswith(".onnx") and not filename.endswith(".bin") and not filename.endswith(".tpar"):
        filename = f"{filename}.tzf.gz" if not filename.endswith(".tzf") else f"{filename}.gz"

    url = f"{HF_BASE}/{filename}"
    dest = MODELS_DIR / filename
    req = urllib.request.Request(url, headers={"User-Agent": "tinyasr-local/1.0"})

    token = os.environ.get("HF_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")

    print(f"Downloading {url} -> {dest}")
    with urllib.request.urlopen(req) as resp, open(dest, "wb") as out:
        total = int(resp.headers.get("Content-Length") or 0)
        downloaded = 0
        while chunk := resp.read(1024 * 256):
            out.write(chunk)
            downloaded += len(chunk)
            if total:
                pct = downloaded * 100 // total
                print(f"\r  {downloaded / (1024 * 1024):.1f} / {total / (1024 * 1024):.1f} MiB ({pct}%)", end="", flush=True)
    print("\nDone.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Download TinyASR model packs from Hugging Face.")
    parser.add_argument("models", nargs="*", help="Model filename(s), e.g. en-ru-uk.tzf.gz or gu-bn-pa-si-or-as")
    parser.add_argument("--list", action="store_true", help="List popular model packs")
    args = parser.parse_args()

    if args.list or not args.models:
        print("Popular TinyASR model packs:")
        for name, desc in POPULAR_PACKS.items():
            print(f"  {name:<28} {desc}")
        print("\nExample: uv run python download_model.py gu-bn-pa-si-or-as.tzf.gz")
        return 0

    for model in args.models:
        download_file(model)
    return 0


if __name__ == "__main__":
    sys.exit(main())
