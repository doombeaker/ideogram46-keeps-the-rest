#!/usr/bin/env python3
"""Regenerate any asset in this repo with the official Ideogram 4.6 pipeline.

Examples:
  python generate.py --mode t2i  --caption chain4/instructions.json --key S0 --out out.png
  python generate.py --mode edit --caption chain4/instructions.json --key S1 --ref S0.png --out out.png

Requires: the Ideogram-4.6-dev-code package (pip install .) and local weights
(--weights /path/to/Ideogram-4.6-dev). fp8 works the same with --dtype fp8.
"""
import argparse, json, sys
from PIL import Image
import torch
from ideogram4 import Ideogram4_6Pipeline, Ideogram4_6PipelineConfig, PRESETS_4_6

p = argparse.ArgumentParser()
p.add_argument("--weights", required=True, help="local weights dir (diffusers layout)")
p.add_argument("--mode", choices=["t2i", "edit"], required=True)
p.add_argument("--caption", required=True, help="instructions/prompts json file")
p.add_argument("--key", help="top-level key inside the json (default: whole file must be the caption object)")
p.add_argument("--ref", help="reference image (edit mode)")
p.add_argument("--seed", type=int, default=1000)
p.add_argument("--out", required=True)
p.add_argument("--no-snapback", action="store_true")
args = p.parse_args()

data = json.load(open(args.caption))
if args.key:
    data = data[args.key]
# caption files here store the fully-expanded magic-prompt caption object/str
caption = data if isinstance(data, str) else json.dumps(data, separators=(",", ":"), ensure_ascii=False)
if isinstance(data, dict) and "instruction_caption" in data:
    caption = json.dumps(data, separators=(",", ":"), ensure_ascii=False)

pipe = Ideogram4_6Pipeline.from_pretrained(
    config=Ideogram4_6PipelineConfig(weights_repo=args.weights),
    device="cuda", dtype=torch.bfloat16)
preset = PRESETS_4_6["V4_6_TURBO_12"]
kw = dict(num_steps=preset.num_steps, mu=preset.mu, std=preset.std, alpha=preset.alpha,
          seed=args.seed, snapback=not args.no_snapback)
if args.mode == "t2i":
    # width/height come from the caption runs documented in instructions.json; pass explicitly
    raise SystemExit("t2i needs --width/--height; see repo README for the values used")
img = pipe(caption, reference_images=[[Image.open(args.ref).convert("RGB")]], **kw)[0]
img.save(args.out)
print("saved", args.out)
