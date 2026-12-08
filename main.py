#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern -- scene-locked animation formula.

Writes one production-ready formula text (1-1000 chars) to /output/entry.txt.
The formula locks character, sound and look across every scene so a studio
can run it without asking a question.
"""

import os

FORMULA = (
    "MILO FORMULA\n"
    "LOCK (paste in every prompt): Milo, small orange tabby kitten, big "
    "amber eyes, white chest, pink nose, ringed tail; 2D storybook, soft cel "
    "shading, amber+teal. Same proportions, markings, eyes.\n"
    "TEMPLATE: '[LOCK] Scene: <beat>. Action: <verb>. Camera: <shot>. "
    "Light: <source>. Sound: <cue>.'\n"
    "WORKFLOW: 1) Character sheet, 3 views. 2) Storyboard 6x8s. "
    "3) Keyframes, seed 42. 4) Image-to-video 24fps. 5) Upscale+grade. "
    "6) Mix sound. 7) Reject drift from sheet.\n"
    "TOOLS: Midjourney v6 (--cref, --cw 100, seed 42); Runway Gen-4/Kling "
    "2.1 (camera lock, motion 5); Topaz 4K 24fps; DaVinci LUT 'Rain Amber'; "
    "ElevenLabs -18 LUFS; Suno 72 BPM.\n"
    "SCENES: 1) Rainy alley, Milo shivers. 2) Finds flickering paper "
    "lantern. 3) Lantern lights, glow on wet cobbles. 4) Carries it home. 5) Window glow, Milo curls asleep. 6) Dawn, lantern "
    "dims, Milo smiles.\n"
    "SOUND: rain -18dB every scene; lantern hum 60Hz, +2dB lit; music "
    "swells only at scene 3.\n"
    "LOOK: same LUT, seed, 35mm f/2.8, slow push-ins only."
)


def main() -> None:
    text = FORMULA.strip()
    chars = len(text)
    if not (1 <= chars <= 1000):
        raise SystemExit(f"entry must be 1-1000 chars, got {chars}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {chars} chars to {out_path}")


if __name__ == "__main__":
    main()
