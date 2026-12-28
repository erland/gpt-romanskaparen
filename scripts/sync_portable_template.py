#!/usr/bin/env python3
"""Materialize/check a portable, byte-identical roman template asset."""
from pathlib import Path
import argparse
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates/romanprojekt"
ASSET = ROOT / "portable/romanprojekt-template.json"
KNOWLEDGE = ROOT / "knowledge-upload/project-template-bundle.md"
HEADER = '# Romanprojektmall – revisionslåst version\n\nDetta är den samlade projektmallen för Romanskaparen. Den innehåller manifest, revisionslogg och ett deterministiskt integritetsverktyg som skyddar befintliga kapitel mot oavsiktlig ändring eller återställning. Verktyget har även ett särskilt `audit-legacy`-läge för projektzippar skapade före manifeststandarden.\n\nNär ett nytt projekt skapas ska `scripts/project_integrity.py init` köras innan den första zipen levereras. Ett äldre manifestlöst projekt ska först granskas direkt som zip med `audit-legacy`; därefter skapas en separat revisionslåst migrationsbaslinje där befintliga kapitel måste vara byte-identiska med källzipen. Därefter ska varje filbaserad ändring verifieras, committas med en explicit ändringslista och kontrolleras igen efter att zipen skapats.\n\nMallen `kapitel/kapitelmall.md` finns från början, men inga numeriska kapitelfiler skapas förrän kapiteltexten faktiskt finns. Det förhindrar att tomma mallkapitel räknas som färdiga kapitel.\n\n'

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = []
    for path in sorted(TEMPLATE.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}:
            continue
        content = path.read_bytes()
        files.append({"path": path.relative_to(TEMPLATE).as_posix(),
                      "sha256": hashlib.sha256(content).hexdigest(),
                      "text": content.decode("utf-8")})
    manifest = json.dumps({"schema_version": 1, "files": files},
                          ensure_ascii=False, indent=2) + "\n"
    languages = {".md": "markdown", ".json": "json", ".py": "python", ".yaml": "yaml", ".yml": "yaml", ".css": "css", ".tex": "latex"}
    sections = []
    for entry in files:
        name, content = entry["path"], entry["text"]
        fence = "`" * max(5, 1 + max((len(x) for x in re.findall(r"`+", content)), default=0))
        sections.append(f"## `{name}`\n\n{fence}{languages.get(Path(name).suffix, 'text')}\n{content}{'' if content.endswith(chr(10)) else chr(10)}{fence}\n")
    bundle = HEADER + "\n".join(sections)
    if args.check:
        assert ASSET.read_text(encoding="utf-8") == manifest
        assert KNOWLEDGE.read_text(encoding="utf-8") == bundle
    else:
        ASSET.write_text(manifest, encoding="utf-8")
        KNOWLEDGE.write_text(bundle, encoding="utf-8")
    print("PORTABLE TEMPLATE: PASS")
if __name__ == "__main__":
    main()
