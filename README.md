# Scene-Locked: The Milo Animation Formula

[![Competition](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/maelaozera/milo-animation-formula-20261208/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/maelaozera/milo-animation-formula-20261208/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty **Scene-Locked: The Milo Animation Formula**.

## What it is

`main.py` writes a single production-ready animation formula (991 characters) for **Milo the Orange Cat and the Rain Lantern** to `/output/entry.txt`.

The formula locks character, sound, and look across every scene so a studio can run it without asking a question. It contains:

- **LOCK** — a reusable character block pasted into every prompt: Milo, a small orange tabby kitten with big amber eyes, white chest, pink nose, and ringed tail; 2D storybook style with soft cel shading in amber and teal, with the same proportions, markings, and eyes in every shot.
- **TEMPLATE** — a fixed prompt shape: `[LOCK] Scene: <beat>. Action: <verb>. Camera: <shot>. Light: <source>. Sound: <cue>.`
- **WORKFLOW** — 7 steps: character sheet (3 views), 6×8s storyboard, keyframes (seed 42), image-to-video at 24fps, upscale + grade, sound mix, and rejecting any drift from the character sheet.
- **TOOLS** — Midjourney v6 (`--cref`, `--cw 100`, seed 42), Runway Gen-4 / Kling 2.1 (camera lock, motion 5), Topaz 4K 24fps, DaVinci LUT "Rain Amber", ElevenLabs at −18 LUFS, Suno at 72 BPM.
- **SCENES** — 6 beats: rainy alley where Milo shivers, finding the flickering paper lantern, the lantern lighting and glowing on wet cobbles, carrying it home, window glow with Milo curled asleep, and dawn as the lantern dims and Milo smiles.
- **SOUND** — rain at −18 dB in every scene, lantern hum at 60 Hz (+2 dB when lit), music swelling only at scene 3.
- **LOOK** — same LUT and seed throughout, 35mm f/2.8, slow push-ins only.

## How to run

```bash
python3 main.py
```

This writes the 991-character formula to `/output/entry.txt` and prints `wrote 991 chars to /output/entry.txt`.

The output path can be overridden with the `OUTPUT_PATH` environment variable:

```bash
OUTPUT_PATH=./entry.txt python3 main.py
```

The script validates the entry before writing: it must be 1–1000 characters and not only whitespace.

## Files

- `main.py` — the entry generator (no dependencies, Python 3 standard library only).
- `README.md` — this file.
