# CLAUDE.md

Guide for AI agents working in this repo. **Read `STATE.md` first**, then this file.

## Session budget
The owner is on a limited plan. The repo is the memory; the chat is disposable. Work in small steps, commit after each step, and update `STATE.md` (done / next) at the end of every task. If an earlier run was cut off, check `git status` and clean stale state before doing anything else.

## What this repo is
Sanjay Lagariya's **portfolio**, live at https://sanjaylagariya.vercel.app (Vercel). It is a **single page**: hero, "Selected work" shelf of project books, About, and Say hi. Each project's case study opens in a native `<dialog>` window over the page (deep link `#project-<slug>`). The resume is a separate repo, `Sanju2op/Sanju2op.github.io` (https://sanju2op.github.io).

## Working agreement
The owner wants continuous progress without approval for each step, dummy content where real content is missing, and a running list of what is needed. Real content arrives in pieces; the owner says "continue" when a session limit resets.

## Docs (read only what the task needs)
`STATE.md` resume point · `Docs/TASKS.md` backlog · `Docs/NEEDS.md` what the owner must supply and the dummy content register · `Docs/ARCHITECTURE.md` layout and pipeline · `Docs/DESIGN.md` · `Docs/CONVENTIONS.md` · `Docs/CONTENT.md` · `Docs/SCREENSHOTS.md`. Some of these still describe the old multi-page layout; see `STATE.md`.

## Commands
`npm install`, `npm run dev`, `npm run build` (Node 22.23.4+, Astro 7, versions pinned).

## Deploying and checks
Vercel deploys every push to `main` (`vercel.json`: framework astro, plus redirects from the old page URLs). GitHub Actions CI (`.github/workflows/ci.yml`) does not deploy; it builds and checks: key files, the case study windows, canonical URL, no phone number, no Google Fonts; axe-core accessibility (`scripts/a11y.py`: page, every window, 404, every theme); Lighthouse on the home page (performance 85, others 95).

## Hard rules
1. Dummy content is allowed but must be tracked (`dummy: true` in MDX, `// DUMMY` in data files, listed in `Docs/NEEDS.md`). Nothing may look like a placeholder on the page.
2. Never invent facts the owner has not stated (jobs, dates, awards, metrics, quotes from named people).
3. Content lives in `src/content/projects/*.mdx` and `src/data/site.ts`, not in page files.
4. Look: book cloth (ivory `#FAF9F5` on clay `#A94E32`) plus five other themes; 4.5:1 contrast everywhere. No emoji headings, no cards inside cards, no terminal styling.
5. The shelf must never change size or position on hover (that caused a jitter bug); only the lift and the preview change.
6. No phone number or private details anywhere. CI checks this.
7. Fonts are self-hosted (`@fontsource-variable/*`) with two preloads in `Base.astro`; no third-party font links.
8. Check layout changes at 390, 820 and 1366 px with no horizontal scroll.
9. Do not re-add Next.js, Tailwind or PostCSS config. Do not commit large binaries; the owner uploads images (`Docs/SCREENSHOTS.md`).
10. Domain changes happen in Vercel; then update `astro.config.mjs`, `public/robots.txt` and `ci.yml`.

## Skills
`.agents/skills/frontend-design` for UI work.
