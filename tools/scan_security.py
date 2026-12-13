#!/usr/bin/env python3
"""Сканує текстові файли репозиторію на персональні шляхи, секрети й приватні IP.

    python tools/scan_security.py

XML-файли перевіряються лише на персональні шляхи, щоб не ловити ігровий текст.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}
TEXT_SUFFIXES = {".py", ".md", ".txt", ".yml", ".yaml", ".json", ".toml", ".ini", ".cfg"}

PERSONAL_PATH = re.compile(r"(?:[A-Za-z]:\\\\Users\\\\|/(?:Users|home)/[^/\s]+/)", re.I)
SECRET_PATTERNS = {
    "приватний ключ": re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
    "GitHub token": re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    "AWS key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "секрет у присвоєнні": re.compile(
        r"(?i)\b(?:api[_-]?key|secret|password|passwd|access[_-]?token)\b\s*[:=]\s*['\"][^'\"]{6,}['\"]"
    ),
}
PRIVATE_IP = re.compile(
    r"\b(?:10\.\d{1,3}|192\.168\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3})\.\d{1,3}\b"
)
LOCALHOST = re.compile(r"\b(?:127\.0\.0\.1|localhost)\b", re.I)

findings: list[str] = []


def scan(path: Path) -> None:
    rel = path.relative_to(REPO).as_posix()
    try:
        lines = path.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    except OSError as exc:
        findings.append(f"{rel}: не читається: {exc}")
        return
    is_xml = path.suffix.lower() == ".xml"
    for number, line in enumerate(lines, 1):
        if PERSONAL_PATH.search(line):
            findings.append(f"{rel}:{number}: персональний шлях")
        if is_xml:
            continue
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(line):
                findings.append(f"{rel}:{number}: {label}")
        if PRIVATE_IP.search(line):
            findings.append(f"{rel}:{number}: приватна IP-адреса")
        if LOCALHOST.search(line):
            findings.append(f"{rel}:{number}: localhost/127.0.0.1")


for path in REPO.rglob("*"):
    if not path.is_file():
        continue
    if any(part in SKIP_DIRS for part in path.parts):
        continue
    if path.suffix.lower() not in TEXT_SUFFIXES and path.suffix.lower() != ".xml":
        continue
    if path.name in {"SHA256SUMS.txt"}:
        continue
    if path.resolve() == Path(__file__).resolve():
        continue
    scan(path)

if findings:
    for item in findings:
        print("FAIL  " + item)
    print(f"\nЗнайдено {len(findings)} підозрілих місць")
    sys.exit(1)
print("OK    персональних шляхів, секретів, приватних IP і localhost не знайдено")
