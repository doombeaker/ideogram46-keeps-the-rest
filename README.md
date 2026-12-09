# Ideogram 4.6 open weights - test artefacts

Early-access test run for the Ideogram 4.6 open weights.
Hardware: single H20 (96GB). Pipeline: bf16 resident unless stated (fp8 numbers in the post).
Every image in this repo has its prompt and instruction JSON next to it.

| folder | what |
|---|---|
| chain4/ | four-edit chain on one living room photo, with the instruction JSON per step |
| crowds/ | native 4K, 6 and 10 person lineups |
| densetext/ | dense small text stress cases |
| relight/ | relighting via prompt only, no mask |
| styles/ | t2i style spread |
| color-drift/ | the one colour word that drifted |
| scripts/ | generation, pixel-diff, weight checksum |

## chain4 — the headline experiment

`S0.png` is the t2i base (2048×1536). S1→S4 each add exactly one thing with snapback on:

| step | edit | pixels changed | untouched region |
|---|---|---|---|
| S1 | + sofa | 4.3% | bit-identical to S0 |
| S2 | + rug | 2.5% | bit-identical to S0 |
| S3 | + cat | 1.5% | bit-identical to S0 |
| S4 | + pendant light | 1.2% | bit-identical to S0 |

Reproduce the "pixels changed" column with `scripts/diff_pixels.py S3.png S4.png`.
Reproduce the chain with `scripts/generate.py` (see its docstring).

## Notes

- 4K renders: the six/ten-person lineups in `crowds/` are 2400px JPEG for the repo; raw 4096×2752 PNGs ship in the GitHub Release attached to this repo.
- All captions are the fully-expanded (magic-prompt) instruction JSON actually fed to the pipeline, so runs are reproducible with `--no-magic-prompt` verbatim.
