#!/usr/bin/env python3
"""Chat retains canonical files and plain-text portable template; no expanded Skill copies."""
from pathlib import Path
import json
import zipfile
ROOT=Path(__file__).resolve().parents[1]
source=ROOT/"templates/romanprojekt"
files={p.relative_to(source).as_posix():p.read_bytes() for p in source.rglob("*") if p.is_file()}
archive,=(ROOT/"dist").glob("romanskaparen-chat-*.zip")
with zipfile.ZipFile(archive) as z:
    names=set(z.namelist())
    for name,data in files.items():
        # Canonical builder omits README.md in expanded template tree.
        if Path(name).name!="README.md":
            assert z.read("templates/romanprojekt/"+name)==data, name
        for skill in ("romanplanering","revisionssakerhet"):
            assert f"assistant/skills/{skill}/assets/romanprojekt/{name}" not in names
    manifest=json.loads(z.read("assistant/skills/romanplanering/assets/romanprojekt-template.json"))
    assert {e["path"]:e["text"].encode("utf-8") for e in manifest["files"]}==files
print("CHAT TEMPLATE: PASS")
