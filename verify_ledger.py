#!/usr/bin/env python3
import json,sys
from pathlib import Path
d=json.loads(Path(__file__).with_name("CLAIMS.json").read_text())
bad=[]
for c in d["claims"]:
    for b in c["evidence"]+c["counter_evidence"]:
        if b not in c["seals"]: bad.append((c["id"],b))
print(f'{len(d["claims"])} claims; unresolved bundle refs: {len(bad)}')
for x in bad: print("  ",x)
sys.exit(0 if not bad else 1)
