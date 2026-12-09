#!/usr/bin/env python3
"""Verify a local Ideogram 4.6 weights download against HF LFS sha256 oids.

  python verify_sha256.py --repo-id ideogram-ai/Ideogram-4.6-dev --local /path/to/weights
Needs network once to list the tree; token from HF_TOKEN env or ~/.hf_read_token.
Motivation: a corrupted download loads 'successfully' and silently renders black images.
"""
import argparse, hashlib, json, os, sys
import requests

p = argparse.ArgumentParser()
p.add_argument("--repo-id", required=True)
p.add_argument("--local", required=True)
a = p.parse_args()
tok = os.environ.get("HF_TOKEN") or open(os.path.expanduser("~/.hf_read_token")).read().strip()
r = requests.get(f"https://huggingface.co/api/models/{a.repo_id}/tree/main",
                 params={"recursive": "true"}, headers={"Authorization": "Bearer " + tok}, timeout=60)
r.raise_for_status()
bad = n = 0
for e in r.json():
    if e["type"] != "file": continue
    oid = e.get("lfs", {}).get("oid")
    if not oid: continue
    n += 1
    p_ = os.path.join(a.local, e["path"])
    if not os.path.exists(p_):
        print("MISSING", e["path"]); bad += 1; continue
    h = hashlib.sha256()
    with open(p_, "rb") as f:
        while (b := f.read(1 << 24)): h.update(b)
    if h.hexdigest() != oid:
        print("BAD    ", e["path"]); bad += 1
print(f"{n - bad}/{n} files OK, {bad} problems")
sys.exit(1 if bad else 0)
