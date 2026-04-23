"""Slice IKEA product images out of the three source screenshots and save
as transparent PNGs into assets/products/.

Run from project root: python3 tools/slice_products.py
"""
from PIL import Image
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC  = os.path.join(ROOT, "_source", "screenshots")
OUT  = os.path.join(ROOT, "assets", "products")
os.makedirs(OUT, exist_ok=True)

# NB: macOS Screenshot filenames contain U+202F (narrow no-break space) before PM
NBSP = "\u202f"
ESSENTIAL = Image.open(os.path.join(SRC, f"Screenshot 2026-04-23 at 6.02.52{NBSP}PM.png")).convert("RGBA")
DESK      = Image.open(os.path.join(SRC, f"Screenshot 2026-04-23 at 6.03.01{NBSP}PM.png")).convert("RGBA")
BTS       = Image.open(os.path.join(SRC, f"Screenshot 2026-04-23 at 6.03.10{NBSP}PM.png")).convert("RGBA")

print(f"essential: {ESSENTIAL.size}")
print(f"desk:      {DESK.size}")
print(f"bts:       {BTS.size}")

def white_to_alpha(img, thr=238, soft=14):
    img = img.convert("RGBA")
    px = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            m = min(r, g, b)
            if m >= thr:
                t = (m - thr) / soft
                if t > 1: t = 1
                px[x, y] = (r, g, b, int(a * (1 - t)))
    return img

def tight(img, pad=6):
    bbox = img.getbbox()
    if not bbox:
        return img
    l, t, r, b = bbox
    w, h = img.size
    return img.crop((max(0,l-pad), max(0,t-pad), min(w,r+pad), min(h,b+pad)))

def crop_save(src, box, name):
    sub = src.crop(box)
    sub = white_to_alpha(sub)
    sub = tight(sub)
    path = os.path.join(OUT, f"{name}.png")
    sub.save(path, "PNG")
    print(f"  {name}.png: {sub.size}")

# ---- Essential Package screenshot (1466 x 802) ----
# Row 1 product-only ~y 85-215, Row 2 ~y 310-450, Row 3 ~y 570-720
print("\n[essential]")
crop_save(ESSENTIAL, (290,  85,  470, 215), "ranen")           # toothbrush holder
crop_save(ESSENTIAL, (500,  85,  720, 215), "tisken")          # hook w/ suction
crop_save(ESSENTIAL, (820,  85, 1080, 215), "ikea365-bowl")    # bowl
crop_save(ESSENTIAL, (1170, 85, 1440, 215), "stuk")            # storage
crop_save(ESSENTIAL, (290, 310,  500, 450), "trysse")          # hanger
crop_save(ESSENTIAL, (500, 310,  760, 450), "svartspoling")    # cutlery
crop_save(ESSENTIAL, (820, 310, 1080, 450), "koppla")          # 3-way socket
crop_save(ESSENTIAL, (1170,310, 1440, 450), "gulvial")         # towel
crop_save(ESSENTIAL, (290, 570,  500, 720), "storavan")        # toilet brush
crop_save(ESSENTIAL, (500, 570,  780, 720), "ikea365-mug")     # mug

# ---- Desk screenshot (949 x 777) ----
# White variant on left, black variant on right. Keep only left white variant.
print("\n[desk]")
crop_save(DESK, (20,  20,  190, 180), "gladhojden")    # desk (white only)
crop_save(DESK, (20, 260,  180, 460), "trotten")       # drawer (white)
crop_save(DESK, (20, 540,  190, 720), "elloven")       # monitor stand (white)

# ---- BTS offer screenshot (1841 x 992) ----
# Row 1 ~y 50-300: PIPLÄRKA, BÖNSYRSA cleaning, BÖNSYRSA organiser, BÖNSYRSA desk pad, BÖNSYRSA book holder
# Row 2 ~y 520-820: ÅFJÄLL (92x183), ÅFJÄLL (Single), NÄSFJÄLLET, RIGGA, GREJIG
print("\n[bts]")
cols = [60, 370, 720, 1070, 1430, 1800]
TOP1, BOT1 = 150, 310    # row 1 product area (below "BTS offer" header)
TOP2, BOT2 = 620, 820    # row 2 product area
crop_save(BTS, (cols[0], TOP1, cols[1], BOT1), "piplarka")
crop_save(BTS, (cols[1], TOP1, cols[2], BOT1), "bonsyrsa-cleaning")
crop_save(BTS, (cols[2], TOP1, cols[3], BOT1), "bonsyrsa-organiser")
crop_save(BTS, (cols[3], TOP1, cols[4], BOT1), "bonsyrsa-deskpad")
crop_save(BTS, (cols[4], TOP1, cols[5], BOT1), "bonsyrsa-bookholder")
crop_save(BTS, (cols[0], TOP2, cols[1], BOT2), "afjall")
crop_save(BTS, (cols[2], TOP2, cols[3], BOT2), "nasfjallet")
crop_save(BTS, (cols[3], TOP2, cols[4], BOT2), "rigga")
crop_save(BTS, (cols[4], TOP2, cols[5], BOT2), "grejig")

print("\ndone")
