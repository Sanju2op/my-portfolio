# Tasks

Status key: [ ] to do, [owner] waiting on Sanjay (details in `Docs/NEEDS.md`). The resume point is in `STATE.md`.

## Done (summary)
- Astro rebuild on Vercel with the domain `sanjaylagariya.vercel.app`; old Next.js files removed
- **Single page** with hero, shelf, About and contact; case studies open in dialog windows; old page URLs redirect (`vercel.json`)
- **Jitter-free shelf**: spines are fixed, the active one lifts, one preview area below; verified with a pointer sweep at 768, 1024 and 1366 px
- Six colour themes with a footer picker (book cloth default); self-hosted fonts with preloads; dummy cover art, portrait and case study text; DI Solutions in the timeline
- Image pipeline ready for real screenshots (`cover:` in a project file, see `Docs/SCREENSHOTS.md`)
- CI: build checks, axe accessibility audit (page, every window, 404, every theme), Lighthouse budget
- `frontend-design` skill in `.agents/skills/`

## Next (in order, one small task each)
1. [ ] Confirm CI and Vercel are green for the newest commit; fix if not
2. [ ] Update `Docs/ARCHITECTURE.md`, `DESIGN.md`, `CONVENTIONS.md`, `SCREENSHOTS.md` for the single page (dialogs, jitter-free shelf; no `/projects/*` pages or per-project social images)
3. [ ] Delete the replaced files if still present: `src/pages/about.astro`, `contact.astro`, `projects/index.astro`, `projects/[slug].astro`, `og/[slug].png.ts`; remove unused rules from `src/styles/global.css`
4. [ ] Shelf polish: spines are at most 8.5 rem wide, so on desktop five books fill only the left two thirds; try wider spines or centring
5. [ ] Use `astro:assets` for the portrait once a real photo arrives
6. [ ] Shelf and dialog check by hand with a keyboard and a screen reader
7. [ ] A short "now" section or notes, once there is something to say
8. [ ] Search Console: add the site and submit the sitemap (needs the owner)

## Waiting on Sanjay (see `Docs/NEEDS.md` for the full list)
- [owner] A real photo; real screenshots for the three featured projects (upload steps in `Docs/SCREENSHOTS.md`); your own words for the bio and the three case studies; your real DI Solutions job title and bullets; MCA and BCA dates
- [owner] Vercel: remove the old domain `my-portfolio-vert-gamma.vercel.app`
- [owner] GitHub: delete the branch `astro-rewrite` here and `terminal-style` in the resume repo (it contains the removed phone number)
- [owner] Update the GitHub profile and LinkedIn once dummy content is replaced

## Notes
- Decision: skip the Sakuga VFX controls (adds weight, clashes with the quiet design) unless asked.
- Test recipe: fresh clone of `main`, `npm install`, `npm run build`, start `python3 -m http.server` inside `dist` and run checks in the same command. `scripts/a11y.py` needs `npm install --no-save axe-core`; Lighthouse needs `npm install --no-save lighthouse@13.6.0` and `CHROME_PATH` set to Playwright's Chromium.

## Definition of done for version 1
Live on the domain; no dummy content; three real case studies with screenshots; CI green; resume and portfolio link to each other.
