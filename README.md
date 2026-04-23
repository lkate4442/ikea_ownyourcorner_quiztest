# 測測你係邊隻書桌生物？ — IKEA Hall Life Quiz

A mobile-first, single-page 1-minute personality quiz matching 5 "desk
creatures" to IKEA hall-life bundles. Built as a single static HTML file
for the "開學，要有一角" campaign.

## Stack

- Single-file `index.html` with Tailwind CDN + inline JS / CSS
- Traditional Chinese + Cantonese copy
- All assets local under `assets/`
- No build step — open `index.html` directly or serve the folder

## Run locally

```bash
python3 tools/serve.py        # http://127.0.0.1:5500
# or
python3 -m http.server 5500
```

## Project structure

```
.
├── index.html              # the app (single file)
├── assets/
│   ├── creatures/          # 5 character illustrations
│   ├── products/           # IKEA product cutouts
│   ├── logo.png            # IKEA logo
│   └── slogan-keyvisual.png# campaign hero
├── tools/                  # dev helpers (not required at runtime)
│   ├── serve.py            # static dev server
│   ├── slice_creatures.py  # regenerate assets/creatures/ from _source/
│   └── slice_products.py   # regenerate assets/products/ from _source/
└── _source/                # raw uploads (gitignored)
    ├── originals/          # Creature1..5.png, Slogan*.png, Logo.png
    ├── screenshots/        # IKEA HK screenshots used for product cutouts
    └── debug/
```

`_source/` is gitignored — it holds the raw uploads that the slicing
scripts consume. The shipping assets under `assets/` are the only files
the site needs at runtime.

## Preview result pages

Append `?debug=<creature-id>` to preview any result page without taking
the quiz:

- `/?debug=night-owl`
- `/?debug=bed-blob`
- `/?debug=altar-guardian`
- `/?debug=social-dog`
- `/?debug=survivor-dino`

## Regenerate cutout assets

If the source files change, re-slice from project root:

```bash
python3 tools/slice_creatures.py
python3 tools/slice_products.py
```
