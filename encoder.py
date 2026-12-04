from crypto_code import CryptoCore
from file_handler import (
    read_txt, write_txt,
    read_docx, write_docx,
    read_xlsx, write_xlsx
)
from pathlib import Path
import json


class Encoder:
    def __init__(self, dac: str):
        self.crypto = CryptoCore(dac)

    def _read_file(self, path: Path) -> tuple[str, str]:
        ext = path.suffix.lower()
        if ext == ".txt":
            return read_txt(path), "txt"
        if ext == ".docx":
            return read_docx(path), "docx"
        if ext in (".xlsx", ".xlsm", ".xls"):
            return read_xlsx(path), "xlsx"
        # default: treat as text
        return read_txt(path), "txt"

    def encode_file(self, path: str) -> str:
        p = Path(path)
        text, ftype = self._read_file(p)

        encoded = self.crypto.encode_text(text)

        data = json.dumps({"type": ftype, "content": encoded})
        out = p.with_suffix(p.suffix + ".enc")
        write_txt(out, data)
        return str(out)

    def decode_file(self, path: str) -> str:
        p = Path(path)
        raw = read_txt(p)
        meta = json.loads(raw)

        decoded_text = self.crypto.decode_text(meta["content"])

        # Always decode to .decoded.txt for safety
        out = p.with_suffix(".decoded.txt")
        write_txt(out, decoded_text)
        return str(out)
