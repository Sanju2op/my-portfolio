# Add a project (portfolio)

One project is one new file: `src/content/projects/<slug>.mdx`. The shelf, the case study window, the cover and the page data are all built from it. Skills live in `src/data/site.ts`.

## Frontmatter
```
---
title: Project name
summary: One or two plain sentences.
stack: [Flutter, Dart]
links: { live: 'https://...', code: 'https://github.com/Sanju2op/...' }   # leave out a link that does not exist
order: 0.1          # lower number comes first
mock: grid          # generated cover: cards, grid, list or blocks; later replace with a real screenshot (see Docs/SCREENSHOTS.md)
dummy: true         # only while any text is a placeholder; list it in Docs/NEEDS.md
---
```

## Body
`## What it is`, `## Features`, `## What I built`, and **`## How I built it with AI`**. Write the last one only from what the repo's plan files and commit history show. Do not invent.

## Order
Once an AI project is live, give it the lowest `order` (for example `0.05`, or a negative number) so it is first on the shelf. Do the same on the resume (`Sanju2op.github.io`, `Docs/ADD-PROJECT.md`).

## Rules
- Do not list RAG, LangChain, LangGraph, vector databases or evals until a live project of the owner uses them.
- A new skill goes into `skills` in `src/data/site.ts`; keep it matching the resume.
- The portfolio is not a book on its own shelf.

## Check
`npm run build` (needs the `overrides` in `package.json`), `python3 scripts/a11y.py <url>` on the built site, no sideways scroll at 390, 820 and 1366 px, then update `STATE.md`.
