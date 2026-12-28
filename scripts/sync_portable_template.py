#!/usr/bin/env python3
"""Materialize/check a portable, byte-identical roman template asset."""
from pathlib import Path
import argparse
import io
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates/romanprojekt"
ASSET = ROOT / "portable/romanprojekt.zip"
KNOWLEDGE = ROOT / "knowledge-upload/project-template-bundle.md"
HEADER = '# Romanprojektmall – revisionslåst version\n\nDetta är den samlade projektmallen för Romanskaparen. Den innehåller manifest, revisionslogg och ett deterministiskt integritetsverktyg som skyddar befintliga kapitel mot oavsiktlig ändring eller återställning. Verktyget har även ett särskilt `audit-legacy`-läge för projektzippar skapade före manifeststandarden.\n\nNär ett nytt projekt skapas ska `scripts/project_integrity.py init` köras innan den första zipen levereras. Ett äldre manifestlöst projekt ska först granskas direkt som zip med `audit-legacy`; därefter skapas en separat revisionslåst migrationsbaslinje där befintliga kapitel måste vara byte-identiska med källzipen. Därefter ska varje filbaserad ändring verifieras, committas med en explicit ändringslista och kontrolleras igen efter att zipen skapats.\n\nMallen `kapitel/kapitelmall.md` finns från början, men inga numeriska kapitelfiler skapas förrän kapiteltexten faktiskt finns. Det förhindrar att tomma mallkapitel räknas som färdiga kapitel.\n\n'

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as archive:
        for path in sorted(TEMPLATE.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}:
                continue
            info = zipfile.ZipInfo(path.relative_to(TEMPLATE).as_posix(), (2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    # Render a lossless textual projection for text-first hosts.
    languages = {".md": "markdown", ".json": "json", ".py": "python", ".yaml": "yaml", ".yml": "yaml", ".css": "css", ".tex": "latex"}
    sections = []
    with zipfile.ZipFile(buf) as source:
        for name in source.namelist():
            content = source.read(name).decode("utf-8")
            fence = "`" * max(5, 1 + max((len(x) for x in __import__("re").findall(r"`+", content)), default=0))
            sections.append(f"## `{name}`\n\n{fence}{languages.get(Path(name).suffix, 'text')}\n{content}{'' if content.endswith(chr(10)) else chr(10)}{fence}\n")
    bundle = HEADER + "\n".join(sections)
    # Compare archive contents rather than compressor bytes across Python/zlib versions.
    if args.check:
        with zipfile.ZipFile(ASSET) as actual, zipfile.ZipFile(buf) as expected:
            assert actual.testzip() is None
            assert actual.namelist() == expected.namelist()
            assert all(actual.read(n) == expected.read(n) for n in expected.namelist())
        assert KNOWLEDGE.read_text() == bundle
    else:
        ASSET.write_bytes(buf.getvalue())
        KNOWLEDGE.write_text(bundle)
    print("PORTABLE TEMPLATE: PASS")
if __name__ == "__main__":
    main()
