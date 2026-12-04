#!/usr/bin/env python3
import hashlib, json, sys
from pathlib import Path
d = json.loads(Path(__file__).with_name("CORPUS.json").read_text())
canon = json.dumps(d, indent=1, sort_keys=True)
want = Path(__file__).with_name("CORPUS_SHA256.txt").read_text().strip()
got = hashlib.sha256(canon.encode()).hexdigest()
print(f"bundles {d['count']}, sha256 {got}")
print("OK" if got == want else "MISMATCH")
sys.exit(0 if got == want else 1)
