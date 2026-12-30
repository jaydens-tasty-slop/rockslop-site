#!/usr/bin/env python3
"""List stock builds that the public rockslop knows and _data/firmware.yml lacks.

Usage: tools/check_firmware.py ROCKSLOP_REPO [REV]     (REV: origin/master)
Run it before each push; fetch in ROCKSLOP_REPO first. Exit code 1: some are missing.
"""
import re
import subprocess
import sys
from pathlib import Path

if len(sys.argv) not in (2, 3):
    sys.exit(__doc__)
rev = sys.argv[2] if len(sys.argv) == 3 else "origin/master"
src = subprocess.run(["git", "-C", sys.argv[1], "show", rev + ":src/device/backup.rs"],
                     check=True, capture_output=True, text=True).stdout
table = re.search(r"const KNOWN: .*?\n\];", src, re.S)
known = re.findall(r'\(Board::(\w+), "([^"]*)", "([0-9a-f]{64})"\)', table[0]) if table else []
if not known:
    sys.exit("No KNOWN table found in backup.rs: has it moved?")
site = (Path(__file__).resolve().parent.parent / "_data/firmware.yml").read_text()
have = set(re.findall(r"^  fp: ([0-9a-f]{64})$", site, re.M))
missing = [k for k in known if k[2] not in have]
for board, name, fp in missing:
    print(f"missing: {board}  {name}  {fp}")
print(f"{len(known)} builds in rockslop {rev}, {len(missing)} missing on the site")
sys.exit(bool(missing))
