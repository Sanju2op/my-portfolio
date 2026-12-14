# STATE

The repo is the memory; the chat is disposable. Read this file first in any new session.

## Resume point
The portfolio is a **single page** (hero, Selected work shelf, About, Say hi) with case studies in native dialog windows. The shelf does not jitter: spines never move or resize; the active one lifts and a preview below changes. The AI-positioning update was applied to `main` on 14 Dec 2026 (the same files were first built and checked on the branch `ai-positioning`; the branch is now redundant and can be deleted on GitHub). **First action next session: confirm CI and Vercel are green for the newest commit** (see "Check deploys" below) and that the six books show on https://sanjaylagariya.vercel.app. If red, fix that before anything else.

### Done (Dec 2026)
- Build fix: `overrides` in `package.json` pins `@astrojs/vite-plugin-astro` to 0.1.3 (0.1.5 broke the build with "Cannot find the built path for ... Base.astro?astro&type=script"; there is no lockfile, so remove the override only after checking that a newer plugin builds).
- The portfolio is deliberately not a book on its own shelf (self-referencing); it is listed on the resume only.
- AI-positioning (checked: build ok, axe passed, no horizontal scroll at 390, 820 and 1366 px, six books):
  - Hero line: "I build web apps end to end, steering AI agents like Claude Code from plan to working product."
  - About: new "How I build" block (four steps) from `howIBuild` in `src/data/site.ts`; "What I work with" matches the resume (with SQL, MCP, Vercel, Linux and hosting (basics)); DI Solutions timeline note updated.
  - Meta description and the social image's second line ("Full-stack developer · builds with AI agents").
  - Streak Tracker renamed Streak Deck: `streak-deck.mdx` replaces `streak-tracker.mdx` (the old `#project-streak-tracker` link no longer works). The GitHub repo is still `streak-tracker-flutter`.
  - Order values: Streak Deck 0.1, Ludo 10X 0.2, Watchlist Companion 0.3, then Testimonials 1, Upwork Clone 2, Keyboard Shop 3. Music App and Template replicas deleted. Testimonials keeps its current description (no AI features are built yet).
  - "How I built it with AI" notes added to Streak Deck and Ludo 10X, from their repos: Streak Deck has `docs/ARCHITECTURE.md`, `CONVENTIONS.md`, `TODO.md` (phased tasks, session notes, numbered bugs), `MEMORY.md` and a screenshots folder; Ludo 10X has `STATE.md`, an audit doc, a production checklist and CI on every push.
  - `Docs/ADD-PROJECT.md`: a new project is one new MDX file (links, stack and the "How I built it with AI" section in it); skills are in `src/data/site.ts`.

### Rules from the owner (14 Dec 2026)
- Do not list RAG, LangChain, LangGraph, vector databases or evals anywhere until a live project of the owner uses them.
- Once an AI project is live, show it first on both sites (lowest `order` here).

### Placeholders (tracked in `Docs/NEEDS.md`)
- Watchlist Companion: text is DUMMY (`dummy: true`); needs a real description, its stack, a "How I built it with AI" note and real screenshots. The repo is not visible under `Sanju2op`; ask for its name and owner. The sign-in blocks visitors, so screenshots matter. The tools used here write text only, so the owner uploads images to `src/assets/shots/` (see `Docs/SCREENSHOTS.md`).
- Case-study text for Testimonials, Upwork Clone and Keyboard Shop is still DUMMY.
- About bio is DUMMY.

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
1. Confirm the deploy and the six books (above).
2. Fill the placeholders above as the owner supplies them.
3. Doc debt: `Docs/ARCHITECTURE.md`, `Docs/DESIGN.md`, `Docs/CONVENTIONS.md`, `Docs/SCREENSHOTS.md` still describe the old multi-page layout (`/projects/[slug]`, per-project social images, shelf that expands). Update them to: single page, dialogs, jitter-free shelf. Also delete now-unused CSS in `src/styles/global.css`.
4. Delete the files that the single page replaced, if still present: `src/pages/about.astro`, `src/pages/contact.astro`, `src/pages/projects/index.astro`, `src/pages/projects/[slug].astro`, `src/pages/og/[slug].png.ts`.
5. Shelf polish: spines are at most 8.5 rem wide, so on desktop six books may not fill the shelf; consider wider spines or centring.
6. See `Docs/TASKS.md` for the rest and `Docs/NEEDS.md` for what the owner must supply (one stale line there still says the portfolio itself is on the shelf).

## Session rules (free plan, limited budget)
- Work in small steps. Run targeted commands, not full rebuilds, unless the task needs it.
- After each task: commit, then update this file (done / next). Never leave work only in the sandbox: the sandbox is wiped between sessions.
- Do not re-read the old chat. Read this file, `CLAUDE.md`, then `git log -5`.
- Keep replies short; no recaps.
- If a command was cut off, assume stale state (stopped servers, half-built `dist/`, lock files). Start from a fresh clone of `main`.
- Building and testing needs a fresh clone of `main`, `npm install`, then start any test server and run checks in the SAME command.
- The connector's pull request form does not show in the chat; to merge a branch, push the files to `main` directly or merge on github.com.
