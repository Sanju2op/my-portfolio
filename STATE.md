# STATE

The repo is the memory; the chat is disposable. Read this file first in any new session.

## Resume point
The portfolio is a **single page** (hero, Selected work shelf, About, Say hi) with case studies in native dialog windows. The shelf does not jitter: spines never move or resize; the active one lifts and a preview below changes. **First action next session: confirm CI and Vercel are green for the newest commit** (see "Check deploys" below) and that the six books show in the right order, with the Watchlist Companion cover and screenshots, on https://sanjaylagariya.vercel.app. If red, fix that before anything else. The branch `ai-positioning` is redundant; delete it on GitHub.

### Done (Dec 2026)
- Build fix: `overrides` in `package.json` pins `@astrojs/vite-plugin-astro` to 0.1.3 (0.1.5 broke the build with "Cannot find the built path for ... Base.astro?astro&type=script"; there is no lockfile, so remove the override only after checking that a newer plugin builds).
- The portfolio is deliberately not a book on its own shelf (self-referencing); it is listed on the resume only.
- AI-positioning: hero line, "How I build" block (`howIBuild` in `src/data/site.ts`), skills matching the resume (SQL, MCP, Vercel, Linux and hosting (basics), AI rows), meta description, social image text, Streak Tracker renamed Streak Deck (`streak-deck.mdx`; the GitHub repo is still `streak-tracker-flutter`), Music App and Template replicas deleted, "How I built it with AI" notes on Watchlist Companion, Ludo 10X and Streak Deck.
- Shelf order, best first and least recently updated last: Watchlist Companion (`order: 0.1`), Ludo 10X (0.2), Streak Deck (0.3), Testimonials (1), Upwork Clone (2), Keyboard Shop (3). Last pushes: Ludo 10X Dec 10, Streak Deck Jun 7, Upwork Clone Mar 19 (archived), Testimonials Feb 21.
- Watchlist Companion has the full case study from the owner, a real cover and seven screenshots (21 Dec 2026). The images were uploaded by the owner as one file, `my-portfolio-upload.zip` (repo root); `scripts/unpack-shots.mjs` unpacks it into `src/assets/shots/` before every build (`prebuild` and `predev` hooks; `vercel.json` has `buildCommand: npm run build`). **The zip must stay until the images exist as normal files**: the connector cannot upload images, so deleting the zip alone would break the build. Cleanup when the owner has uploaded the eight files to `src/assets/shots/` themselves: delete the zip, the script, the two hooks and (optionally) `buildCommand`. Details: `Docs/WATCHLIST-SHOTS.md`. **Never reference an image that is neither in the repo nor in the zip.**
- Cleanup (22 Dec 2026): removed the old multi-page routes `src/pages/about.astro`, `contact.astro`, `projects/index.astro`, `projects/[slug].astro` and `og/[slug].png.ts`. `vercel.json` redirects send `/about`, `/contact`, `/projects` and `/projects/<slug>` to the right place on the home page. The build now makes only `index.html` and `404.html`, and the sitemap lists one URL (checked: build ok, axe passed).
- The demo login is on the resume only, not here. The test counts in the Watchlist note (about 1,970 unit and 88 end-to-end tests) are the owner's numbers and drift; recheck before relying on them.
- `Docs/ADD-PROJECT.md`: a new project is one new MDX file; skills are in `src/data/site.ts`.

### Rules from the owner (14 Dec 2026)
- No RAG, LangChain, LangGraph, vector databases or evals anywhere until a live project of the owner uses them.
- Once an AI project is live, show it first on both sites (lowest `order` here).

### Placeholders (tracked in `Docs/NEEDS.md`)
- Watchlist Companion: needs the repo URL for a Code link (the repo is not visible under `Sanju2op`).
- Streak Deck and Ludo 10X have no real screenshots yet. The `UI Images` folder in the Streak repo shows another app: do not use it. The sandbox cannot reach `*.vercel.app`, `pub.dev` or `storage.googleapis.com`, so the Flutter apps cannot be built or opened here; the owner can allow `*.vercel.app` in the network settings or send screenshots (a zip of images works, same trick).
- Case-study text for Testimonials, Upwork Clone and Keyboard Shop is still DUMMY (`dummy: true`). About bio is DUMMY.
- Optional: `major-project-mern` has a Vercel homepage (https://major-project-mern.vercel.app); add it as the Testimonials live link if it is up.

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
1. Confirm the deploy, the shelf order, the Watchlist screenshots and that `/about` and `/projects/ludo-10x` still redirect (above).
2. Screenshots for Streak Deck and Ludo 10X (see Placeholders), then add them the same way (zip with `src/assets/shots/...` paths; the unpack script handles any file under that folder).
3. Fill the other placeholders above as the owner supplies them.
4. Doc debt: `Docs/ARCHITECTURE.md`, `Docs/DESIGN.md`, `Docs/CONVENTIONS.md`, `Docs/SCREENSHOTS.md` still describe the old multi-page layout (`/projects/[slug]`, per-project social images, shelf that expands). Update them to: single page, dialogs, jitter-free shelf. Also delete now-unused CSS in `src/styles/global.css`.
5. Shelf polish: spines are at most 8.5 rem wide, so on desktop six books may not fill the shelf; consider wider spines or centring.
6. See `Docs/TASKS.md` for the rest and `Docs/NEEDS.md` for what the owner must supply.

## Session rules (free plan, limited budget)
- Work in small steps. Run targeted commands, not full rebuilds, unless the task needs it.
- After each task: commit, then update this file (done / next). Never leave work only in the sandbox: the sandbox is wiped between sessions.
- Do not re-read the old chat. Read this file, `CLAUDE.md`, then `git log -5`.
- Keep replies short; no recaps.
- If a command was cut off, assume stale state (stopped servers, half-built `dist/`, lock files). Start from a fresh clone of `main`.
- Building and testing needs a fresh clone of `main`, `npm install`, then start any test server and run checks in the SAME command.
- The connector's pull request form does not show in the chat; push files to `main` directly. The connector cannot upload images.
