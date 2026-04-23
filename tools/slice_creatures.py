"""Process Creature1..5.png (already transparent) into assets/creatures/.
Tight-crops each to its non-transparent bounding box with small padding.

Run from project root: python3 tools/slice_creatures.py
"""
from PIL import Image
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "_source", "originals")
OUT = os.path.join(ROOT, "assets", "creatures")
os.makedirs(OUT, exist_ok=True)

MAPPING = {
    "Creature1.png": "night-owl",
    "Creature2.png": "bed-blob",
    "Creature3.png": "altar-guardian",
    "Creature4.png": "social-dog",
    "Creature5.png": "survivor-dino",
}

def tight(img, pad=4):
    bb = img.getbbox()
    if not bb:
        return img
    l, t, r, b = bb
    w, h = img.size
    return img.crop((max(0, l - pad), max(0, t - pad), min(w, r + pad), min(h, b + pad)))

for src, name in MAPPING.items():
    path = os.path.join(SRC, src)
    im = Image.open(path).convert("RGBA")
    im = tight(im)
    out = os.path.join(OUT, f"{name}.png")
    im.save(out, "PNG")
    print(f"{src} -> assets/creatures/{name}.png  {im.size}")
