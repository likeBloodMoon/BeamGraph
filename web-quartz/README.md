# Publish BeamGraph free on GitHub Pages (Quartz 4)

Quartz 4 turns this Obsidian vault into a searchable public website with backlinks, hover previews, dark and light mode and an interactive graph view. GitHub Pages hosts it for free.

## Setup

1. Set up Quartz 4 next to your repo (or on a `web` branch):
   ```bash
   git clone https://github.com/jackyzha0/quartz.git beamgraph-web
   cd beamgraph-web
   npm install
   ```
2. Copy the BeamGraph content and config:
   - Copy `web-quartz/quartz.config.ts` into the Quartz root.
   - Copy `.github/workflows/deploy.yml` from `web-quartz/deploy.yml`.
   - Copy the vault folders (`00 - Start Here/` through `12 - Publishing & Support/`, without `08` and `09`, plus `99 - Templates & Canvases/`) into Quartz's `content/` directory. Copy `00 - Start Here/index.md` to `content/index.md` as the site homepage. This is the same folder list `deploy.yml` copies. Many notes link into `09 - Sources & Verification/` (for example the Verification Ledger); those links have no page on the site unless you add `08` and `09` to the list in both places.
3. Turn on GitHub Pages:
   - Push to GitHub, then go to Settings → Pages → Build and deployment → Source and choose GitHub Actions.
   - Every push then rebuilds and deploys the site.
