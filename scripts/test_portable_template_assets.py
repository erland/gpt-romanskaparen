#!/usr/bin/env python3
"""Verify portable template materialization and reject nested ZIP payloads."""
from pathlib import Path
import io
import json
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "templates/romanprojekt"
FILES = {p.relative_to(SOURCE).as_posix():p.read_bytes() for p in SOURCE.rglob("*") if p.is_file()}
assert {".github/workflows/verify.yml", ".github/workflows/build-book.yml", "scripts/project_integrity.py"} <= set(FILES)
targets = {"plugin":"skills", "claude-skills":"skills", "claude-plugin":"skills", "opencode":".opencode/skills","chat":"assistant/skills"}
archives = list((ROOT / "dist").glob("romanskaparen-*.zip"))
assert len(archives) == 8
for archive in archives:
    with zipfile.ZipFile(archive) as outer:
        for entry in outer.infolist():
            if entry.is_dir():
                continue
            assert not entry.filename.lower().endswith(".zip"), (archive.name, entry.filename)
            assert not zipfile.is_zipfile(io.BytesIO(outer.read(entry))), (archive.name, entry.filename)
for target, prefix in targets.items():
    archive, = (ROOT / "dist").glob(f"romanskaparen-{target}-*.zip")
    with zipfile.ZipFile(archive) as outer, tempfile.TemporaryDirectory() as td:
        for skill in ("romanplanering","revisionssakerhet"):
            base = f"{prefix}/{skill}"
            dest = Path(td)/skill
            dest.mkdir()
            asset = dest/"romanprojekt-template.json"
            script = dest/"materialize_roman_template.py"
            asset.write_bytes(outer.read(f"{base}/assets/{asset.name}"))
            script.write_bytes(outer.read(f"{base}/scripts/{script.name}"))
            restored = dest/"novel"
            subprocess.run([sys.executable,str(script),str(asset),str(restored)],check=True)
            assert {p.relative_to(restored).as_posix():p.read_bytes() for p in restored.rglob("*") if p.is_file()} == FILES
            assert not any(n.startswith(f"{base}/assets/romanprojekt/") for n in outer.namelist())
            # Verify that a real initialized project can be created from the restored files.
            tool = restored/"scripts/project_integrity.py"
            subprocess.run([sys.executable,str(tool),"init",str(restored),"--slug","portable-test","--project-id","test-portable","--revision","0","--zip-name","portable-test-r0000.zip"],check=True,capture_output=True)
            subprocess.run([sys.executable,str(tool),"verify",str(restored)],check=True,capture_output=True)
            # Never overwrite an existing project.
            assert subprocess.run([sys.executable,str(script),str(asset),str(restored)],capture_output=True).returncode != 0
            # Refuse a tampered hash or an unsafe path before creating a destination.
            for field,value in (("text","tampered"),("path","../escape")):
                data = json.loads(asset.read_text(encoding="utf-8"))
                data["files"][0][field] = value
                bad = dest/"bad.json"
                bad.write_text(json.dumps(data),encoding="utf-8")
                blocked = dest/"blocked"
                assert subprocess.run([sys.executable,str(script),str(bad),str(blocked)],capture_output=True).returncode != 0
                assert not blocked.exists()
        if target=="claude-plugin":
            assert "skills/start/SKILL.md" in outer.namelist()
    print(f"{target}: {len(FILES)} byte-identical template files; init/verify PASS")
archive, = (ROOT / "dist").glob("romanskaparen-claude-project-*.zip")
with zipfile.ZipFile(archive) as z:
    assert z.read("project/knowledge/project-template-bundle.md") == (ROOT/"knowledge-upload/project-template-bundle.md").read_bytes()
print("PORTABLE TEMPLATE ASSETS: PASS; no nested ZIP in any of 8 archives")
