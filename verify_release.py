"""Verify the distributed MegaStar companion file hashes (Python 3, standard library)."""
from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent
manifest = root / "SHA256SUMS.txt"
failed = []
count = 0
for line in manifest.read_text(encoding="utf-8-sig").splitlines():
    if not line.strip():
        continue
    expected, name = line.split(maxsplit=1)
    path = root / name.strip()
    count += 1
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        failed.append(name)
print(f"{count - len(failed)} of {count} files verified.")
for name in failed:
    print("FAIL:", name)
raise SystemExit(1 if failed else 0)
