#!/usr/bin/env python3
"""Check the real emitted engine manifest and run its declared self-test."""
from pathlib import Path, PurePosixPath
import hashlib, json, subprocess, sys, tempfile, zipfile
ROOT=Path(__file__).resolve().parents[1]
archive,=(ROOT/"dist").glob("romanskaparen-engine-*.zip")
with tempfile.TemporaryDirectory() as td, zipfile.ZipFile(archive) as z:
    manifest=json.loads(z.read("engine-package.json"))
    assert manifest["engine_id"]=="romanskaparen"
    assert archive.name==f"romanskaparen-engine-{manifest['version']}.zip"
    assert z.testzip() is None
    assert len(z.namelist())==len(set(z.namelist()))
    assert set(z.namelist())==set(manifest["files"])|{"engine-package.json"}
    for name,digest in manifest["files"].items():
        path=PurePosixPath(name)
        assert not path.is_absolute() and ".." not in path.parts and "\\" not in name
        assert hashlib.sha256(z.read(name)).hexdigest()==digest
    assert set(manifest["required_files"]) <= set(manifest["files"])
    z.extractall(td)
    subprocess.run([sys.executable,str(Path(td)/manifest["entrypoint"])],check=True)
print("ENGINE PACKAGE: PASS")
