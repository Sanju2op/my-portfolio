# STATE

The repo is the memory; the chat is disposable. Read this file first in any new session.

## Resume point
The portfolio is a **single page** (hero, Selected work shelf, About, Say hi) with case studies in native dialog windows. The shelf does not jitter: spines never move or resize; the active one lifts and a preview below changes. **First action next session: confirm CI and Vercel are green for the newest commit** (see "Check deploys" below). If red, fix that before anything else.

### Done (Dec 2026)
- Added three live apps to the shelf: Ludo 10X (live: ludo-10x.vercel.app, private repo so no Code link), Streak Tracker (live: streakdeck.vercel.app, renamed from streak-tracker-flutter.vercel.app; code link), Watchlist Companion (live, needs an ID and password; text is DUMMY, `dummy: true`). Files: `src/content/projects/{ludo-10x,streak-tracker,watchlist-companion}.mdx`. Text comes from the project READMEs; no role or year, because the owner has not stated them.
- The portfolio is deliberately **not** a book on its own shelf (self-referencing); it is listed on the resume only. The `portfolio-site.mdx` entry was removed.
- Sort order: the three apps use `order: 0.1`, `0.2`, `0.3` so they come before the existing projects (orders 1 to 5). Eight books fit the shelf (checked at 390, 820 and 1366 px with nine: no horizontal scroll, labels fit, axe passed).
- The resume repo (`Sanju2op/Sanju2op.github.io`) lists the same apps plus the portfolio.
- **Build was red on GitHub Actions** ("Cannot find the built path for /src/layouts/Base.astro?astro&type=script&index=0&lang.ts" while rendering /404). Cause: the floating transitive dependency `@astrojs/vite-plugin-astro` 0.1.5 (there is no lockfile). Fix: `overrides` in `package.json` pins it to 0.1.3, the version Astro 7.4.12 asks for; verified with a fresh `npm install` and `npm run build` (all required files present, axe passed). Remove the override only after checking that a newer plugin builds.

## Check deploys (small commands)
```
python3 - <<'EOF'
import json,urllib.request,time
def get(u,n=120):
    for i in range(n):
        try: return json.load(urllib.request.urlopen(u,timeout=15))
        except Exception: time.sleep(0.8)
r=get('https://api.github.com/repos/Sanju2op/my-portfolio/actions/runs?per_page=1')['workflow_runs'][0]; print(r['status'],r['conclusion'],r['head_sha'][:7])
d=get('https://api.github.com/repos/Sanju2op/my-portfolio/deployments?per_page=1')[0]; print([a['state'] for a in get(d['statuses_url'])[:1]])
EOF
```
The GitHub API is rate limited from the sandbox; the loop retries.

## Next small tasks (one at a time, commit after each)
1. Confirm deploys are green (above), and that the three new books show on https://sanjaylagariya.vercel.app.
2. Doc debt: `Docs/ARCHITECTURE.md`, `Docs/DESIGN.md`, `Docs/CONVENTIONS.md`, `Docs/SCREENSHOTS.md` still describe the old multi-page layout (`/projects/[slug]`, per-project social images, shelf that expands). Update them to: single page, dialogs, jitter-free shelf. Also delete now-unused CSS in `src/styles/global.css` (`.projects`, `.cover`, `.pager`, `.case` sidebar rules still used by the dialog; keep `.facts`, `.banner`, `.prose`, `.case`).
3. Delete the files that the single page replaced, if still present: `src/pages/about.astro`, `src/pages/contact.astro`, `src/pages/projects/index.astro`, `src/pages/projects/[slug].astro`, `src/pages/og/[slug].png.ts`.
4. Shelf polish: spines are at most 8.5 rem wide, so on desktop the books may not fill the shelf; consider wider spines or centring.
5. When the owner supplies it: real Watchlist Companion description, screenshots for the new projects (`Docs/SCREENSHOTS.md`).
6. See `Docs/TASKS.md` for the rest and `Docs/NEEDS.md` for what the owner must supply.

## Session rules (free plan, limited budget)
- Work in small steps. Run targeted commands, not full rebuilds, unless the task needs it.
- After each task: commit, then update this file (done / next). Never leave work only in the sandbox: the sandbox is wiped between sessions.
- Do not re-read the old chat. Read this file, `CLAUDE.md`, then `git log -5`.
- Keep replies short; no recaps.
- If a command was cut off, assume stale state (stopped servers, half-built `dist/`, lock files). Start from a fresh clone of `main`.
- Building and testing needs a fresh clone of `main`, `npm install`, then start any test server and run checks in the SAME command.
