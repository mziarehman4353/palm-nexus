#!/usr/bin/env python3
# Verify SHA256SUMS.txt entries in a release directory (stdlib only).
from pathlib import Path
import hashlib, sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
checks=root/'SHA256SUMS.txt'
if not checks.exists():raise SystemExit('Missing SHA256SUMS.txt')
n=0
for line in checks.read_text(encoding='utf8').splitlines():
    if not line.strip():continue
    digest, rel=line.split('  ',1)
    p=(root/rel).resolve()
    if not p.is_relative_to(root):raise SystemExit('Unsafe path')
    if not p.is_file():raise SystemExit('Missing '+rel)
    got=hashlib.sha256(p.read_bytes()).hexdigest()
    if got!=digest:raise SystemExit('Mismatch '+rel)
    n+=1
print('PASS: verified',n,'SHA256 entries')
