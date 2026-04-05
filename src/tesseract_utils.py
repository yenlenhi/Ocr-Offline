from __future__ import annotations

import os
import shutil
from pathlib import Path
from typing import Optional


COMMON_TESSERACT_PATHS = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe",
    r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    r"C:\Tesseract-OCR\tesseract.exe",
    "/usr/bin/tesseract",
    "/usr/local/bin/tesseract",
    "/opt/homebrew/bin/tesseract",
)


def configure_pytesseract(pytesseract_module) -> Optional[str]:
    """Point pytesseract to a valid executable even if PATH is stale."""
    configured = getattr(pytesseract_module.pytesseract, "tesseract_cmd", "")
    candidates = []

    if configured:
        candidates.append(configured)

    env_cmd = os.environ.get("TESSERACT_CMD")
    if env_cmd:
        candidates.append(env_cmd)

    which_cmd = shutil.which("tesseract")
    if which_cmd:
        candidates.append(which_cmd)

    candidates.extend(COMMON_TESSERACT_PATHS)

    for candidate in candidates:
        if not candidate:
            continue

        candidate_path = Path(candidate)
        if not candidate_path.exists():
            continue

        pytesseract_module.pytesseract.tesseract_cmd = str(candidate_path)

        tessdata_dir = candidate_path.parent / "tessdata"
        if tessdata_dir.exists():
            os.environ["TESSDATA_PREFIX"] = str(tessdata_dir)

        return str(candidate_path)

    return None
