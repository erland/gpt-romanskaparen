#!/usr/bin/env python3
"""Materialize the plain-text portable template in an empty directory."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath


def materialize(manifest: Path, destination: Path) -> None:
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if data["schema_version"] != 1 or not isinstance(data["files"], list):
        raise ValueError("Unsupported template format")

    files: dict[str, bytes] = {}
    seen: set[str] = set()
    for entry in data["files"]:
        name = entry["path"]
        path = PurePosixPath(name)
        if (not path.parts or path.is_absolute() or path.as_posix() != name
                or ".." in path.parts or "\\" in name or ":" in name
                or ".git" in path.parts or name.casefold() in seen):
            raise ValueError(f"Unsafe or duplicate path: {name}")
        seen.add(name.casefold())
        content = entry["text"].encode("utf-8")
        if hashlib.sha256(content).hexdigest() != entry["sha256"]:
            raise ValueError(f"SHA-256 mismatch: {name}")
        files[name] = content
    required = {"project-manifest.json", "revision-log.md", "scripts/project_integrity.py",
                ".github/workflows/verify.yml", ".github/workflows/build-book.yml"}
    if not required <= files.keys():
        raise ValueError("Incomplete roman template")
    for name in files:
        if any(p.as_posix().casefold() in seen for p in PurePosixPath(name).parents):
            raise ValueError(f"File/directory collision: {name}")

    if destination.is_symlink() or (destination.exists() and
            (not destination.is_dir() or any(destination.iterdir()))):
        raise ValueError("Destination must be a new or empty directory")

    destination.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    for name, content in files.items():
        if (destination / name).read_bytes() != content:
            raise OSError(f"Materialization verification failed: {name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    materialize(args.manifest, args.destination)
    print("ROMAN TEMPLATE MATERIALIZED: PASS")


if __name__ == "__main__":
    main()
