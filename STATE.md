# STATE

The repo is the memory; the chat is disposable. Read this file first in any new session.

## Resume point
The portfolio is now a **single page** (hero, Selected work shelf, About, Say hi) with case studies in native dialog windows. The shelf no longer jitters: spines never move or resize; the active one lifts and a preview below changes. This was pushed in the latest commit and tested locally (layout at 6 widths, a pointer sweep, dialogs by keyboard, mouse, backdrop and deep link, axe in every theme and every window). **First action next session: confirm CI and Vercel are green for the newest commit** (see "Check deploys" below). If red, fix that before anything else.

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
1. Confirm deploys are green (above).
2. Doc debt: `Docs/ARCHITECTURE.md`, `Docs/DESIGN.md`, `Docs/CONVENTIONS.md`, `Docs/SCREENSHOTS.md` still describe the old multi-page layout (`/projects/[slug]`, per-project social images, shelf that expands). Update them to: single page, dialogs, jitter-free shelf. Also delete now-unused CSS in `src/styles/global.css` (`.projects`, `.cover`, `.pager`, `.case` sidebar rules still used by the dialog; keep `.facts`, `.banner`, `.prose`, `.case`).
3. Delete the files that the single page replaced, if still present: `src/pages/about.astro`, `src/pages/contact.astro`, `src/pages/projects/index.astro`, `src/pages/projects/[slug].astro`, `src/pages/og/[slug].png.ts`.
4. Shelf polish: spines are at most 8.5 rem wide, so five books fill only the left two thirds of the shelf on desktop; consider wider spines or centring.
5. See `Docs/TASKS.md` for the rest and `Docs/NEEDS.md` for what the owner must supply.

## Session rules (free plan, limited budget)
- Work in small steps. Run targeted commands, not full rebuilds, unless the task needs it.
- After each task: commit, then update this file (done / next). Never leave work only in the sandbox: the sandbox is wiped between sessions.
- Do not re-read the old chat. Read this file, `CLAUDE.md`, then `git log -5`.
- Keep replies short; no recaps.
- If a command was cut off, assume stale state (stopped servers, half-built `dist/`, lock files). Start from a fresh clone of `main`.
- Building and testing needs a fresh clone of `main`, `npm install`, then start any test server and run checks in the SAME command.
