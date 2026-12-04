# DAC Encoder/Decoder — Beginner Edition

Ultra-simple DAC-based file encoder/decoder. Supports TXT, DOCX and XLSX. Includes a small Tkinter GUI and a CLI entrypoint.

Files created:

- `params.py` — DAC parameter validation and access
- `crypto_core.py` — encode/decode character shifts
- `file_handlers.py` — read/write helpers for txt/docx/xlsx
- `encoder.py` — file-level encode/decode with metadata
- `gui.py` — simple Tkinter GUI
- `main.py` — CLI entrypoint
- `build_exe.txt` — PyInstaller notes

Requirements (optional):

```
python-docx
openpyxl
```

Usage (CLI):

```
python main.py encode myfile.txt 1234567890
python main.py decode myfile.txt.enc 1234567890
python main.py gui
```
