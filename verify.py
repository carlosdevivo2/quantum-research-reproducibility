#!/usr/bin/env python3
"""Verify the eight distributed supplements locally with the Python standard library.

This reads file bytes only. It does not extract ZIPs or execute research scripts.
Run on a fresh checkout before regenerating any results.
"""
from hashlib import sha256
from pathlib import Path, PurePosixPath
import re
import sys
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parent
DIRECTORY = "reading-time-from-a-quantum-reference"


def manifest(data):
    entries = {}
    for line in data.decode("utf-8").splitlines():
        digest, relative = line.split(maxsplit=1)
        path = PurePosixPath(relative)
        if (not re.fullmatch(r"[0-9a-f]{64}", digest) or path.is_absolute()
                or ".." in path.parts or not path.parts or str(path) in entries):
            raise ValueError(f"Invalid or duplicate entry for {relative}")
        entries[str(path)] = digest
    if not entries:
        raise ValueError("Empty checksum list")
    return entries


def check(data, expected, name):
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch for {name}")


def verify_archive(path):
    with ZipFile(path) as z:
        names = [item.filename for item in z.infolist() if not item.is_dir()]
        if len(names) != len(set(names)):
            raise ValueError(f"Duplicate member in {path.name}")
        candidates = [n for n in names if PurePosixPath(n).name == "SHA256SUMS"]
        if len(candidates) != 1:
            raise ValueError(f"Expected one manifest in {path.name}")
        name = candidates[0]
        folder = PurePosixPath(name).parent
        entries = manifest(z.read(name))
        expected = {str(folder / k) for k in entries}
        if expected != set(names) - {name}:
            raise ValueError(f"Archive and manifest disagree in {path.name}")
        for relative, digest in entries.items():
            member = str(folder / relative)
            check(z.read(member), digest, f"{path.name}/{member}")
        return len(entries)


def main():
    catalog = manifest((ROOT / "SHA256SUMS").read_bytes())
    ref = f"{DIRECTORY}/SHA256.txt"
    if ref not in catalog or len(catalog) != 8:
        raise ValueError("Expected seven ZIPs and the Reading Time manifest")
    total = 0
    for name, digest in catalog.items():
        path = ROOT / name
        data = path.read_bytes()
        check(data, digest, name)
        if name == ref:
            entries = manifest(data)
            for relative, expected in entries.items():
                src = (path.parent / relative).resolve()
                if path.parent not in src.parents:
                    raise ValueError(f"Invalid path {relative}")
                check(src.read_bytes(), expected, relative)
            count = len(entries)
        elif path.suffix == ".zip":
            count = verify_archive(path)
        else:
            raise ValueError(f"Unexpected supplement {name}")
        print(f"OK  {count:3}  {name}")
        total += count
    print(f"Integrity checks passed for {total} files across {len(catalog)} supplements.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, BadZipFile) as error:
        sys.exit(f"Verification failed. {error}")
