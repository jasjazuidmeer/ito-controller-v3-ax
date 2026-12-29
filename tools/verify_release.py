#!/usr/bin/env python3
"""Verify the SHA-256 hashes of the files listed in the release manifest."""
import hashlib
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "SHA256SUMS.json").read_text(encoding="utf-8"))
errors = []
for name, expected in manifest.items():
    path = root / name
    if not path.is_file():
        errors.append(f"Missing: {name}")
    elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        errors.append(f"Mismatch: {name}")
for error in errors:
    print(error)
print(f"Checked {len(manifest)} files, {len(errors)} errors")
sys.exit(bool(errors))
