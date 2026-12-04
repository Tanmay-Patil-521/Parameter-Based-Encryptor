from pathlib import Path
from docx import Document
import openpyxl


# ----- TXT -----
def read_txt(path: Path) -> str:
    return path.read_text(errors="ignore")


def write_txt(path: Path, text: str):
    path.write_text(text)


