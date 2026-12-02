# Desi Dhaba by Taste of Lahore

Bilingual restaurant website for Desi Dhaba in Lisbon. The published site is the generated `site/` directory, which includes the current Version 4 menu, restaurant information, and food photography.

## GitHub Pages

The workflow in `.github/workflows/pages.yml` publishes `site/` on every push to `main`. Enable GitHub Pages for the repository with **GitHub Actions** as the build and deployment source.

## Rebuild the website

From the repository root, run:

```bash
python3 tools/build_site.py
```

The menu is maintained in `data/menu.json`; Version 4 food photographs are in `menu/v4/img/`.
