# Lucas Fang · GitHub Profile (`lucialuka`)

Profile source, adaptive light/dark SVG generators, and automated stats refresh workflow for `https://github.com/lucialuka`.

## Files

- `README.md` — GitHub profile README using `<picture>` adaptive light/dark SVGs (`hero-light/dark.svg`, `openassembler-light/dark.svg`, `activity-light/dark.svg`).
- `scripts/generate_artwork.py` — Rebuilds `hero-light.svg`, `hero-dark.svg`, `openassembler-light.svg`, and `openassembler-dark.svg`.
- `scripts/update_stats.py` — Fetches public GitHub stats and updates `activity-light.svg`, `activity-dark.svg`, and cache keys in `README.md` and `preview/index.html`.
- `scripts/build_preview.py` — Renders `preview/index.html` from `README.md` (requires `markdown-it-py`).
- `.github/workflows/profile-stats.yml` — Runs `scripts/update_stats.py` every 6 hours.

## Refresh Locally

```bash
python3 scripts/generate_artwork.py
python3 scripts/update_stats.py
python3 scripts/build_preview.py
```
