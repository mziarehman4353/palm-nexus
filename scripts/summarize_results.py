#!/usr/bin/env python3
# Print file and row counts for locally stored published aggregate result CSVs.
from pathlib import Path
import csv,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
for p in sorted(root.rglob('*.csv')):
    with p.open(newline='',encoding='utf8') as f:
        rows=sum(1 for _ in csv.DictReader(f))
    print(str(p),rows)
