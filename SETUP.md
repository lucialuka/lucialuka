# Lucas Fang · GitHub Profile (`lucialuka`)

Profile source and adaptive light/dark SVG generators for `https://github.com/lucialuka`.

## Files

- `README.md` — GitHub profile README using `<picture>` adaptive light/dark SVGs (`hero-light/dark.svg`, `interests-light/dark.svg`, `openassembler-light/dark.svg`).
- `scripts/generate_artwork.py` — Rebuilds the hero, interests, and OpenAssembler light/dark SVGs.
- `scripts/build_preview.py` — Renders `preview/index.html` from `README.md` (requires `markdown-it-py`).

## Refresh Locally

```bash
python3 scripts/generate_artwork.py
python3 scripts/build_preview.py
```
