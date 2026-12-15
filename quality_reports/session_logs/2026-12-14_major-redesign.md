# Session log — 2026-12-14 · major_redesign (AOP Lab identity)

**Goal:** carry the new AOP Lab identity (R:/Dropbox/aop_logo/exports) through the Hugo site, on branch `major_redesign`.
**Plan:** quality_reports/plans/polished-crafting-walrus-of-87ab7667-e57f-44f7-9f8d-2045e91a99d4.md (APPROVED 2026-12-14).

## Decisions
- Platform: keep Hugo 0.84.1 + Academic 4.6.3; own layouts/partials/SCSS overrides (Rafa).
- Plan reviewed by 3 adversarial reviewers (brand, Hugo feasibility, UX/a11y); 6 CRITICAL / 16 MAJOR, all grounded, folded into plan v2.
- Mockup rounds: v1 (light paper + dark navy hex hero, Space Grotesk/Plex) rejected — heavy/boxy, typography, hero, generic.
  v2 (PolyU-style night city + network, DM Sans) rejected — "still not it".
  Concept board A–D: Rafa picked **A · Atlas** (paper page, hex map as hero, numbered plates, index lists, bibliography).
- Type: serif headings + sans body → Source Serif 4 / DM Sans / DM Mono (Space Grotesk only inside logo files).
- Rule: every visual change is mocked up and approved before coding. Inline visuals always allowed in this project.

## Progress
- Branch `major_redesign` created from claude/aop-identity-redesign-6d652e HEAD (5cfb5b3).
- Step 0 (mockup gate): real map data exported from aopdata (Fortaleza 2019; CMATT60 by PT, TMISA, CMAET15 walk, R003) via
  quality_reports/mockups/assets/export_fortaleza.R → assets/fortaleza.js (2,185 hexes).
- Standalone Atlas mockups: quality_reports/mockups/{index,publicacoes,software,equipe}.html + assets/atlas.css/js; served by
  .claude/launch.json "mockups" (python http.server :8765, worktree root). Desktop PNGs in mockups/png/.
- Fixed: reversed-class NA hexes rendered dark (health plate); mobile overflow (grid 1fr → minmax(0,1fr)); mobile headline moved above map.
- Headless Edge clips below ~500px wide → mobile checked in the browser pane at 390px instead (no mobile PNGs).
- Noticed: static/img/package_logo/aopdata1_logo.png is the OLD aopdata sticker → swap for exports/aopdata/logo.png (track B).
- Waiting on Rafa's approval of the mockups before any Hugo/SCSS work.

## Mockup round 4 (Rafa's feedback)
- Home: hero only. The plates, Sobre, software index, publications and projects sections were removed.
- Publications: the cover thumbnail sits on the right, and each item has the link buttons from the current site (Preprint, PDF, Citar, Código, Dados, DOI, plus custom `links`). The list is built from front matter by `assets/gen_pubs.py`.
- Team: round photos (168 px; 132 px on mobile), centred captions.

## Hugo build, first pass (Rafa approved the mockups, "start Hugo build")
- Baseline: the master build gives 1060 HTML paths. The branch build has 0 missing and 0 new (URL parity holds).
- Theme hooks: data/themes/aop.toml and data/fonts/aop.toml; params theme/font = aop, plugins_js = ["aop"], per-language og image.
- Overrides: site_head(+_map) adds favicons, the css2 font link and an absolute og:image, and fixes the manifest link (it was already broken on master: index.webmanifest vs manifest.webmanifest). Also overridden: navbar (compacting header, PT|EN switch), site_footer, li_compact (publication rows: thumbnail + the same page_links buttons), widgets/people (336 px fills, round), the new widget aop_hero, and index.webmanifest.
- Home: new 0-atlas.md (pt/en). The old 1-3-hero.md are set active = false; their content is kept.
- Hero map: static/img/maps/fortaleza_jobs.svg (49 KB gzipped) with the annotation overlaid as an inline SVG.
- SCSS: custom.scss imports the assets/scss/aop/ partials. Old Google @imports dropped.
- Gotcha: Bootstrap's `.mark` class paints a yellow background, so the logo classes were renamed to brand-mark/footer-mark.
- Deferred: self-hosted fonts (needs a download OK), removing Font Awesome, the software index table (needs front matter), and Track B content items.
