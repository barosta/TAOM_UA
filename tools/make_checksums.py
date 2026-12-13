#!/usr/bin/env python3
"""Генерує SHA256SUMS.txt для всіх файлів папки TAOM_UA/.

    python tools/make_checksums.py
"""
from __future__ import annotations

import hashlib
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
MODULE = REPO / "TAOM_UA"
OUT = REPO / "SHA256SUMS.txt"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


files = sorted(p for p in MODULE.rglob("*") if p.is_file())
lines = []
for path in files:
    rel = path.relative_to(REPO).as_posix()
    lines.append(f"{sha256(path)}  {rel}")
with OUT.open("w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines) + "\n")
print(f"Записано {len(lines)} хешів у {OUT}")
