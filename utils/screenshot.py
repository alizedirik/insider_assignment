from __future__ import annotations

import os
from datetime import datetime


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def save_screenshot(driver, test_name: str, out_dir: str = "artifacts/screenshots") -> str:
    ensure_dir(out_dir)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in test_name)
    file_path = os.path.join(out_dir, f"{safe_name}_{ts}.png")
    driver.save_screenshot(file_path)
    return file_path
