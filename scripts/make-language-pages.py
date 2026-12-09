#!/usr/bin/env python3
# Writes <path>/index.md for every language in _data/languages.yml from its _data/i18n/<code>.yml strings.
import json
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent

def scalar(text, key):
    match = re.search(rf'^{key}:\s*(.+)$', text, re.M)
    value = match.group(1).strip()
    return json.loads(value) if value.startswith('"') else value

languages = re.findall(r'- code: (\S+)\n  path: (\S+)', (root / "_data/languages.yml").read_text(encoding="utf-8"))
for code, path in languages:
    if code == "en":
        continue
    strings = (root / f"_data/i18n/{code}.yml").read_text(encoding="utf-8")
    page = root / path.strip("/") / "index.md"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(
        "---\n"
        "layout: home\n"
        f"lang: {code}\n"
        f"permalink: {path}\n"
        f"title: {json.dumps(scalar(strings, 'title'), ensure_ascii=False)}\n"
        f"description: {json.dumps(scalar(strings, 'description'), ensure_ascii=False)}\n"
        "---\n",
        encoding="utf-8",
    )
    print("wrote", page.relative_to(root))
