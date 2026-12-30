# TinyASR Local Setup

Local browser-based (WebAssembly SIMD) runner for **TelegramMessenger/TinyASR** (`dkaraush/tinyasr`) — runs 100% offline on CPU with zero GPU and no Hugging Face API key required.

## Run Locally

Start the local server (includes COOP/COEP headers for multi-threaded WebAssembly):

```powershell
node server.mjs
```

Then open:

- http://127.0.0.1:8080/web/

## Installed Models (`models/`)

- `en-ru-uk.tzf.gz` — English, Russian, Ukrainian
- `silero_vad.onnx.gz` — Voice Activity Detection
- `tinylid.bin.gz` — Spoken Language Identification
- `tinypar.tpar.gz` — Automatic paragraph splitting

## Add More Languages

List popular packs or download another language pack (e.g. Sinhala/East Indic, Hindi, French/German, Arabic):

```powershell
uv run python download_model.py --list
uv run python download_model.py gu-bn-pa-si-or-as.tzf.gz
```
