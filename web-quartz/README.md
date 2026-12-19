# The BeamGraph website

The vault is published as a website with [Quartz 4](https://quartz.jzhao.xyz/): search, backlinks, hover previews, dark and light mode, and an interactive graph of the notes on every page. GitHub Pages hosts it for free.

## How it is built

`.github/workflows/pages.yml` runs on every push to `main`. It downloads a fixed Quartz version, copies every numbered vault folder into it, uses `web-quartz/quartz.config.ts` as the site config, builds the site and publishes it. Quartz itself is not stored in this repository.

## One-time setup

1. On GitHub open the repository's Settings, then Pages.
2. Under "Build and deployment" set Source to "GitHub Actions".
3. Push to `main`, or run the "Website" workflow by hand from the Actions tab.

The site then appears at `https://<user>.github.io/<repository>/`. If you fork the repository, change `baseUrl` in `web-quartz/quartz.config.ts` to your own address.

## Build it on your own computer

You need Node 22 or newer.

```bash
git clone https://github.com/jackyzha0/quartz.git quartz-build
cd quartz-build
git checkout d25a6ea
npm ci
rm -rf content && mkdir content
cp -r ../[0-9][0-9]\ -\ * content/
mv "content/00 - Start Here/index.md" content/index.md
cp ../web-quartz/quartz.config.ts quartz.config.ts
npx quartz build --serve
```

Then open `http://localhost:8080`. The `quartz-build` folder is ignored by git.

## Limits

- Obsidian `.canvas` files are not shown on the website. The page `Pipeline Diagrams` shows the same five diagrams as SVG images, made by `scripts/canvas_to_svg.py`.
- The graph on the website is Quartz's own. It does not use the folder colours of the Obsidian graph view.
