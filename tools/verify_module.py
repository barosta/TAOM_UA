#!/usr/bin/env python3
"""Перевірка цілісності зібраного модуля TAOM_UA.

Запуск із кореня репозиторію:
    python tools/verify_module.py

Скрипт не використовує мережу й не змінює файли.
"""
from __future__ import annotations

import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
MODULE = REPO / "TAOM_UA"
RU = re.compile(r"[ыэъё]")
errors: list[str] = []
warnings: list[str] = []


def fail(message: str) -> None:
    errors.append(message)
    print(f"FAIL  {message}")


def warn(message: str) -> None:
    warnings.append(message)
    print(f"WARN  {message}")


def ok(message: str) -> None:
    print(f"OK    {message}")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


if not MODULE.is_dir():
    sys.exit(f"Немає папки модуля: {MODULE}")

# 1. XML: парсинг, кількість рядків, російські літери, дублікати id.
xmls = sorted(MODULE.rglob("*.xml"))
strings = 0
ru_hits = 0
for path in xmls:
    rel = path.relative_to(REPO).as_posix()
    try:
        tree = ET.parse(path)
    except ET.ParseError as exc:
        fail(f"{rel}: помилка XML: {exc}")
        continue
    ids: set[str] = set()
    for el in tree.iter():
        tag = el.tag.split("}")[-1]
        if tag == "string":
            strings += 1
            sid = el.get("id")
            if sid:
                if sid in ids:
                    # У MCM є відомий дубль MCMUISettings_Name, який повторюється
                    # і в оригінальному EN-файлі TAOM.Dependencies. Не ламаємо
                    # паритет із upstream, але фіксуємо як попередження.
                    warn(f"{rel}: дубльований id '{sid}' (можлива особливість upstream)")
                ids.add(sid)
        for text in (el.text, el.tail):
            if text and RU.search(text):
                ru_hits += 1
                fail(f"{rel}: російські літери у тексті: {text[:60]!r}")

if ru_hits == 0:
    ok("російських літер ыэъё немає")
ok(f"XML-файлів: {len(xmls)}; елементів <string>: {strings}")

# 2. Обов'язкові файли.
required = [
    "SubModule.xml",
    "bin/Win64_Shipping_Client/UkrainianTextProcessor.dll",
    "ModuleData/Languages/UA/TAOM/language_data.xml",
    "ModuleData/Languages/UA/Native/language_data.xml",
    "ModuleData/Languages/UA/SandBox/language_data.xml",
    "ModuleData/Languages/UA/SandBoxCore/language_data.xml",
]
for rel in required:
    if (MODULE / rel).is_file():
        ok(rel)
    else:
        fail(f"немає обов'язкового файлу: {rel}")

# 3. SubModule.xml: залежності та DLL.
submodule_path = MODULE / "SubModule.xml"
if submodule_path.is_file():
    root = ET.parse(submodule_path).getroot()
    deps = {e.get("Id") for e in root.findall("./DependedModules/DependedModule")}
    if "Ukrainization by Kovalskiy" in deps:
        fail("жорстка залежність від Ukrainization by Kovalskiy")
    else:
        ok("залежності від Ukrainization by Kovalskiy немає")
    if "LOTRLOME_Armory" in deps:
        fail("LOTRLOME_Armory має бути optional metadata, а не жорстка залежність")
    metas = {
        e.get("id"): e.get("optional")
        for e in root.findall("./DependedModuleMetadatas/DependedModuleMetadata")
    }
    if str(metas.get("LOTRLOME_Armory", "")).lower() == "true":
        ok("LOTRLOME_Armory — optional")
    else:
        fail("немає optional-метаданих для LOTRLOME_Armory")
    classes = {
        e.get("value")
        for e in root.findall("./SubModules/SubModule/SubModuleClassType")
    }
    dlls = {
        e.get("value")
        for e in root.findall("./SubModules/SubModule/DLLName")
    }
    if "UkrainianTextProcessor.SubModule" in classes:
        ok("SubModule UkrainianTextProcessor.SubModule присутній")
    else:
        fail("немає SubModule UkrainianTextProcessor.SubModule")
    if "UkrainianTextProcessor.dll" in dlls:
        ok("DLLName UkrainianTextProcessor.dll присутній")
    else:
        fail("немає DLLName UkrainianTextProcessor.dll")

# 4. Контрольні суми.
sums_path = REPO / "SHA256SUMS.txt"
if not sums_path.is_file():
    fail("немає SHA256SUMS.txt")
else:
    listed: set[str] = set()
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            fail(f"некоректний рядок SHA256SUMS.txt: {line!r}")
            continue
        digest, rel = parts
        rel = rel.strip().lstrip("*")
        listed.add(rel)
        path = REPO / rel
        if not path.is_file():
            fail(f"у SHA256SUMS.txt немає файлу: {rel}")
        elif sha256(path) != digest.lower():
            fail(f"невідповідний SHA-256: {rel}")
    actual = {
        p.relative_to(REPO).as_posix()
        for p in MODULE.rglob("*")
        if p.is_file()
    }
    missing = sorted(actual - listed)
    extra = sorted(listed - actual)
    if missing:
        fail(f"файли не внесені в SHA256SUMS.txt: {', '.join(missing[:5])}")
    if extra:
        fail(f"у SHA256SUMS.txt зайві файли: {', '.join(extra[:5])}")
    if not missing and not extra:
        ok(f"SHA-256 збігається для {len(actual)} файлів модуля")

print()
if warnings:
    print(f"Попереджень: {len(warnings)}")
if errors:
    print(f"ПРОВАЛЕНО: {len(errors)} помилок")
    sys.exit(1)
print("УСПІХ: модуль виглядає цілісним")
