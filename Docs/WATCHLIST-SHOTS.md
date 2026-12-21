# Watchlist Companion screenshots

**Status (21 Dec 2026): done.** The eight images (1600 px wide WebP, 40 to 98 KB each) were uploaded as one file, `my-portfolio-upload.zip`, in the repo root. GitHub does not unzip uploads, so `scripts/unpack-shots.mjs` unpacks it into `src/assets/shots/` before every build (npm hooks `prebuild` and `predev`; `vercel.json` runs `npm run build` so the hook always runs). The case study `watchlist-companion.mdx` uses `watchlist-dashboard.webp` as its cover and shows the other seven in a Screenshots section.

Images: `watchlist-dashboard.webp` (cover), `watchlist-inbox.webp`, `watchlist-series-progress.webp`, `watchlist-tonight.webp`, `watchlist-connect-ai.webp`, `watchlist-stats.webp`, `watchlist-themes.webp` (three styles side by side), `watchlist-phone.webp` (four phone screens side by side). The source set was 40 screenshots of a demo library of 26 titles (no private data; poster images are not shown).

## Cleaner setup later (optional)
The tools used here cannot upload images. When the owner uploads the eight files as normal files to `src/assets/shots/`, delete `my-portfolio-upload.zip`, `scripts/unpack-shots.mjs`, the `prebuild` and `predev` lines in `package.json` and `"buildCommand"` in `vercel.json` (optional).

**Never reference an image that is not in the repo or in the zip: a missing image breaks the build.**

## Other projects
- Streak Deck: the repo's `UI Images` folder holds screenshots of a different app (reference images with other people's names). **Do not use them.** Real screenshots need the live app (https://streakdeck.vercel.app) or screenshots from the owner.
- Ludo 10X: no screenshots found; same: live app (https://ludo-10x.vercel.app) or the owner's screenshots.
- The sandbox cannot reach `*.vercel.app`, `pub.dev` or `storage.googleapis.com` (network allow-list), so the Flutter apps cannot be built or opened here. The owner can allow `*.vercel.app` in the network settings; then screenshots can be taken at 390 and 1366 px. Uploading them still needs the zip trick above or the owner's upload.
