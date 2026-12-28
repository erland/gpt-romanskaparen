#!/usr/bin/env python3
"""Verify complete portable templates, including hidden novel-specific workflows."""
from pathlib import Path
import io
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "templates/romanprojekt"
FILES = {p.relative_to(SOURCE).as_posix():p.read_bytes() for p in SOURCE.rglob("*") if p.is_file()}
assert {".github/workflows/verify.yml", ".github/workflows/build-book.yml", "scripts/project_integrity.py"} <= set(FILES)
targets = {"plugin":"skills", "claude-skills":"skills", "claude-plugin":"skills", "opencode":".opencode/skills","chat":"assistant/skills"}
for target, prefix in targets.items():
    archive, = (ROOT / "dist").glob(f"romanskaparen-{target}-*.zip")
    with zipfile.ZipFile(archive) as outer:
        for skill in ("romanplanering","revisionssakerhet"):
            path=f"{prefix}/{skill}/assets/romanprojekt.zip"
            with zipfile.ZipFile(io.BytesIO(outer.read(path))) as inner:
                assert inner.testzip() is None
                assert {n:inner.read(n) for n in inner.namelist()} == FILES
            assert not any(n.startswith(f"{prefix}/{skill}/assets/romanprojekt/") for n in outer.namelist())
        if target=="claude-plugin":
            assert "skills/start/SKILL.md" in outer.namelist()
    print(f"{target}: {len(FILES)} byte-identical template files")
archive, = (ROOT / "dist").glob("romanskaparen-claude-project-*.zip")
with zipfile.ZipFile(archive) as z:
    assert z.read("project/knowledge/project-template-bundle.md") == (ROOT/"knowledge-upload/project-template-bundle.md").read_bytes()
print("PORTABLE TEMPLATE ASSETS: PASS")
