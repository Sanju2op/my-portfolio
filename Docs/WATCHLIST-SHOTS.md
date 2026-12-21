# Watchlist Companion screenshots (pending upload)

The owner supplied 40 screenshots (20 desktop, 20 phone; demo library of 26 titles, no private data, poster images not shown). Eight web-sized files were prepared (1600 px wide WebP, 40 to 98 KB each, about 550 KB in total):

`watchlist-dashboard.webp` (cover), `watchlist-inbox.webp`, `watchlist-series-progress.webp`, `watchlist-tonight.webp`, `watchlist-connect-ai.webp`, `watchlist-stats.webp`, `watchlist-themes.webp` (three styles side by side), `watchlist-phone.webp` (four phone screens side by side).

The tools used here cannot upload images, so the owner uploads them. **Do not edit the MDX before the files exist in `src/assets/shots/`: a missing image breaks the build.**

## Steps
1. Owner: on github.com open `my-portfolio` → `src/assets/shots/` → *Add file* → *Upload files*, add the eight files (unzip `watchlist-shots-for-upload.zip` first), commit to `main`. On a phone, open the desktop site view.
2. Session: list `src/assets/shots/` and confirm all eight files are there.
3. Session: in `src/content/projects/watchlist-companion.mdx` replace the line `mock: list` with `cover: ../../assets/shots/watchlist-dashboard.webp`, and insert the block below before `## What I built`.
4. Build, run `scripts/a11y.py`, check there is no sideways scroll in the case study window at 390 and 1366 px (tested before: no overflow, axe passed), push, update `STATE.md` and `Docs/NEEDS.md`.

## Block to insert
```
## Screenshots
![The Inbox, where captured titles wait to be sorted into lists](../../assets/shots/watchlist-inbox.webp)

![A series page with the exact episode progress and which season is next](../../assets/shots/watchlist-series-progress.webp)

![The Tonight page suggesting titles, each with the reason it was picked](../../assets/shots/watchlist-tonight.webp)

![The Connect an AI app page with the MCP server address and setup steps for Claude, ChatGPT and Gemini](../../assets/shots/watchlist-connect-ai.webp)

![The Stats page with watch time, monthly activity and top genres](../../assets/shots/watchlist-stats.webp)

![The dashboard in three visual styles: Noir light, Obsidian dark and Soft light](../../assets/shots/watchlist-themes.webp)

![The phone layout: dashboard, Tonight, series progress and Connect an AI app](../../assets/shots/watchlist-phone.webp)

The screenshots use a demo library of 26 well-known titles. Poster images are not shown, so cards use the app's "No poster" tile.
```

## Other projects
- Streak Deck: the repo's `UI Images` folder holds screenshots of a different app (reference images with other people's names). **Do not use them.** Real screenshots need the live app (https://streakdeck.vercel.app) or screenshots from the owner.
- Ludo 10X: no screenshots found; same: live app (https://ludo-10x.vercel.app) or the owner's screenshots.
- The sandbox cannot reach `*.vercel.app` (network allow-list). The owner can allow it in the network settings, then screenshots can be taken here at 390 and 1366 px.
