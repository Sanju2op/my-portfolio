# Needs from Sanjay

A running list of what is missing. Send things in pieces, in any order, whenever there is time. The sites use realistic **dummy content** in the meantime, so nothing looks unfinished. When real content arrives, replace the matching dummy item and tick it off here.

Status: [ ] still needed, [x] received and applied.

## How dummy content works
- Dummy text is written to read naturally and avoid hard numbers, so it can be swapped without rewriting the page.
- It is **not visible** on the site (no dashed outlines or notes). It is tracked here and, for projects, with `dummy: true` in the MDX frontmatter.
- Do not post the portfolio or resume anywhere (LinkedIn, applications, profiles) until the dummy items below are replaced.

## Rules you set (14 Dec 2026)
- No RAG, LangChain, LangGraph, vector databases or evals until a live project of yours uses them.
- Once an AI project is live, it goes first on both sites (see `Docs/ADD-PROJECT.md`). Shelf order now: Watchlist Companion, Ludo 10X, Streak Deck, Testimonials, Upwork Clone, Keyboard Shop (best first, least recently updated last).

## A. About you
- [ ] A real portrait photo (portrait orientation, at least 1200 px tall, good light, plain background). Replaces the drawn placeholder
- [ ] Bio: 3 to 4 plain sentences in your own words (who you are, what you like building, what you want next)
- [ ] What you are looking for: kind of role, location or remote, and whether you are open to offers
- [ ] Preferred contact method, if not email

## B. Experience (used on the portfolio and the resume)
- [x] The five DI Solutions bullets and the AI workflow skills (received 14 Dec 2026)
- [ ] Your real job title at DI Solutions
- [ ] Confirm the dates: intern from Dec 2025, employee from Jun 2026
- [ ] MCA start and end months; BCA years (for example 2021 to 2024)
- [ ] Any certifications or courses worth listing (optional)

## C. Projects
On the shelf now: Watchlist Companion, Ludo 10X, Streak Deck, Testimonials system, Upwork Clone, Keyboard Shop (the portfolio itself is not a book; Music App and Template replicas were removed).

For each of the three older projects (Testimonials system, Upwork Clone, Keyboard Shop):
- [ ] 3 real screenshots: overview, one key screen, one detail (PNG or JPG, at least 1600 px wide). **How to add them: see `Docs/SCREENSHOTS.md`** (upload to `src/assets/shots/`, then one line in the project file). The site resizes them and converts them to WebP by itself
- [ ] A live link, or confirm "code only" (`major-project-mern` has a Vercel homepage: https://major-project-mern.vercel.app)
- [ ] Your role (solo or team size) and the year
- [ ] Confirm the tech stack (the Upwork Clone and Keyboard Shop stacks are not stated yet)
- [ ] Your own words for: the problem, what you built, one hard part, the result (real numbers if you have them)

Watchlist Companion:
- [x] Case study text (received 14 Dec 2026)
- [ ] The repo URL for a Code link (it is not visible under `Sanju2op`)
- [ ] Real screenshots (visitors cannot get past the sign-in)
- [ ] Recheck the test counts in the "How I built it with AI" note (about 1,970 unit and 88 end-to-end tests) before publishing
- [ ] Decide if the demo login should also appear on the portfolio (it is on the resume only)

Streak Deck and Ludo 10X:
- [ ] Confirm the descriptions (taken from their READMEs) and add a screenshot each. The Ludo 10X repo is private, so it has no Code link
- [ ] Optional: say if `freelancerhub` should be added too

## D. Accounts and links (only when the dummy content is replaced)
- [ ] Update GitHub profile and LinkedIn to link to https://sanjaylagariya.vercel.app and the resume
- [ ] LinkedIn headline and About text matching the website
- [ ] Pin your best 3 to 4 GitHub repositories and give each a short README
- [ ] Google Search Console: add the site and submit the sitemap (needs you to log in once to verify ownership)

## E. Actions only you can do (no tool can)
- [ ] Vercel: remove the old domain `my-portfolio-vert-gamma.vercel.app` (my-portfolio → Settings → Domains → Remove)
- [ ] GitHub: delete the branches `astro-rewrite` and `ai-positioning` in `my-portfolio`
- [ ] GitHub: delete the branches `terminal-style` and `ai-positioning` in `Sanju2op.github.io` (`terminal-style` contains the removed phone number)
- [ ] Upload image files (screenshots, photo) to GitHub yourself; the tools used here can only write text files

## F. Optional extras
- [ ] Two real quotes from a teammate, mentor or teacher, with their permission, name and role
- [ ] Topics for short notes or a "now" page
- [ ] A logo or personal mark, if you want one instead of the "SL" monogram
- [ ] A custom domain (not needed)

## Dummy content register
Everything below is placeholder and should be replaced. Update this table when something changes.

| Dummy item | Where it lives | Replace with |
|---|---|---|
| Portrait | `src/pages/portrait.svg.ts`, used on home and About | A real photo (see `Docs/SCREENSHOTS.md` for the upload steps; the two `<img>` tags then use `astro:assets`) |
| Project cover images | `src/pages/covers/[slug].svg.ts`; `mock` in each MDX | Real screenshots; set `cover:` in each MDX and remove `mock` (see `Docs/SCREENSHOTS.md`) |
| Case study text (problem, what I built, what was hard, result), role, year | `src/content/projects/testimonials-system.mdx`, `upwork-clone.mdx`, `keyboard-shop.mdx` | Your own words and facts; then remove `dummy: true` |
| About bio | `bio` in `src/data/site.ts` | Your real bio |

Resume placeholders are listed in the resume repo's `Docs/NEEDS.md`.
