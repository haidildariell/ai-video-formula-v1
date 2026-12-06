"""Best AI Video Formula for Animation.

Writes the entry text to /output/entry.txt (UTF-8, single text).
Stdlib only. No network, no subprocess.
"""

import os

ENTRY_TEXT = """Template: "[CHARACTER] [ACTION] in [SCENE], [EMOTION], 2D flat vector, consistent style --sref STYLE_REF --seed 4242". Workflow: Generate one Midjourney reference of [CHARACTER], lock seed 4242 and style ref; run each scene via img2img using the same slots; animate 4s clips in Runway Gen-2 at 24fps, 512x512; stitch in CapCut. Tool chain: Midjourney \u2192 Runway Gen-2 \u2192 CapCut \u2192 ElevenLabs. Locks: Character = seed 4242 + saved ref URL; Sound = ElevenLabs voice "Adam" plus one ambient loop; Look = --sref STYLE_REF + 2D flat vector. Repeat by changing only [ACTION] and [SCENE]."""


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry("/output/entry.txt", ENTRY_TEXT)


if __name__ == "__main__":
    main()
