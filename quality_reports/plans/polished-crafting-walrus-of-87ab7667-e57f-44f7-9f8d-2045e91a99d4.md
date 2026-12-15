# Plan: AOP Lab website identity system (branch `major_redesign`)

Status: DRAFT v2. Revised after 3 adversarial reviews (brand, Hugo feasibility, UX/a11y/content) · 2026-12-14

## Context

The site (`ipea.gov.br/acessooportunidades`) still looks like the default Hugo Academic 4.6.3 theme. It has a blue `#2962ff`, five Google Fonts in `assets/scss/custom.scss` (Lobster, Oswald, Montserrat, Work Sans, PT Sans), the 2020 logos (`static/img/logos/logo_*_teste.png`) and the name "AOP-Lab". The new identity in `R:/Dropbox/aop_logo/exports` sets the following:

- a navy and orange hex-grid mark
- Space Grotesk as the brand typeface
- 11 colour tokens
- usage rules (`README.md`, `usage_sheet.png`)
- "AOP Lab" in running text

The goal is to carry that identity across the website at the level of peer labs.

**Decisions (Rafa, 2026-12-14):**
- Stay on Hugo 0.84.1 extended. Override layouts and partials in the site's `layouts/` instead of forking the theme. No platform migration.
- **Direction: "Atlas"**, chosen after three mockup rounds. Rafa rejected v1 (dark navy hero, boxy tiles, all-sans type) as heavy, generic and the wrong type, and v2 (PolyU-style night city) as "still not it". From the 4-concept board he picked **A · Atlas**: a light paper page that reads like a printed atlas, where **the hexagon accessibility map itself is the hero**.
- **Type: serif headings + sans body** (Rafa's pick over all-sans and Space Grotesk headings).
- Inline mockups are always allowed in this project. **Every visual change is mocked up and approved before it is coded** (§4 step 0).

**Atlas idiom** (mockup v3, `aop_lab_home_mockup_v3_atlas`):
- Hero: a large H3 map on paper, with a sequential ramp from paper to navy.
  - One orange origin cell with a leader-line annotation.
  - Legend and indicator caption set in mono.
  - City pills to switch the map.
  - Serif headline "Um atlas do acesso às oportunidades nas cidades brasileiras", with two text links as calls to action (no button blocks).
- Sections are numbered **"pranchas" (plates)**: mono kicker ("Prancha 01 · Fortaleza, 2019"), serif title, small map thumbnail.
- Data and software appear as an **index** (hairline rows: name in mono, one-line purpose, language). Publications appear as a **bibliography** (year in mono, serif title, lab members in bold).
- No solid tiles or dark bands. A light footer with a hairline. Navy ink, slate secondary. Orange appears only in the mark and the map's origin cell.

The dark-hero material below (§1.1 dark tokens, §1.2 dark ramp, §2 hero) is **superseded by the Atlas idiom**. Dark tokens are kept only for the map page and a possible dark footer.

**Scope:** two tracks. **A: identity** (this plan's core). **B: content clean-up** needed by the new templates, listed separately in §5. Each item in B is shown to Rafa before it is applied.

**What the references contribute** (all six checked in the browser):

| Site | Takeaway |
|---|---|
| mobscilab.com (Leeds) | Paper `#FBFAF7` with one accent. Map hero with a caption. About as a key-value block. Citations with lab members in bold. |
| urbansystemslab.com | Mission hero with 2–3 calls to action. Tools shown as "products". |
| citiesinmotionlab.org | Status tags on research. Partner wall. |
| mobility-science-lab.com | A network or graph used as atmosphere in the hero. |
| its.ucla.edu Transportation Equity | A plain-language "What is access to opportunities?" explainer. |
| interactive-or.net | Each tool shown as a product: screenshot, numbered features, "Learn more". |

What sets AOP apart from all six is **the H3 map plus the "street-gap" geometry of the mark**. Those get the visual weight. Sticker grids and logo walls are supporting elements.

## 1. Identity system

### 1.1 Colour tokens (`assets/scss/_tokens.scss`)

Brand tokens are copied verbatim from `exports/tokens/palette.css`, which remains the source. Semantic tokens are scoped per surface. Ratios were computed with the WCAG 2.1 formula.

**Light surfaces** (paper `#FAF8F3`, raised `#FFFFFF`)

| Token | Value | Ratio on paper | Use |
|---|---|---|---|
| `--ink` | `#003049` | 13.0 | headings, nav, active-nav bar (3 px), section rule, bullets (navy 6 px square) |
| `--text` | `#1B2A33` | 13.9 | body |
| `--text-muted` | `#4D6D7E` | 5.2 | meta, captions, **input borders** (≥ 3:1) |
| `--rule` | `#BFCBD1` | 1.56 | decorative hairlines only, never a control border |
| `--link` | navy text, 1 px navy underline; hover 2 px | | |
| `--focus` | 3 px `#003049` outline + 2 px white offset | | |
| `--accent` | `#F77F00` | 2.48 | **non-informative decoration only**: hover underline thickening, inside the full mark, map highlight. Never text, never a standalone shape, never the only state cue |

**Dark band `#001D2C`** (hero, footer)

| Token | Value | Ratio | Use |
|---|---|---|---|
| `--on-dark` | `#FFFFFF` | 17.3 | text |
| `--on-dark-muted` | `#BFCBD1` (mist) | ≥ 4.5 (record exact figure at build) | secondary text |
| `--on-dark-accent` | `#FFB060` | 9.6 | map origin cell, CTA hover |
| `--focus-dark` | 3 px `#FFB060` | 9.6 | focus ring on dark |

Logos on the dark band: `*_reversed.svg`, only on `#001D2C`. Reversed on navy `#003049` is an explicit "Don't".

**aopdata** (teal `#155E66` / amber `#F2A541`) is used only inside the aopdata component or sticker. The page shell around it stays navy.

**Mode:** light only, on purpose (`day_night = false`). `favicon.svg` already adapts to the browser theme. A dark mode can come later from the reversed palette.

### 1.2 Data-viz palettes (validated with the color-palette tooling before use)
- **Sequential on light:** mist → slate → navy, interpolated in OKLCH. Highest value = navy.
- **Sequential on dark (hero map):** slate → mist → white. The origin is `#FFB060`. Alternatively, put the map on a paper panel inside the band and use the light ramp.
- **Categorical (≤ 4 series):** navy, slate, mist + one orange highlight. Run a CVD and greyscale check on each chart type.

### 1.3 Type (self-hosted, OFL). Revised to serif + sans after the mockup rounds
- **Source Serif 4** 400/600 (italic 400): headings, plate titles, publication titles. Its optical sizes give an atlas or book feel.
- **DM Sans** 400/700: body, nav, UI and links.
- **DM Mono** 400: kickers ("Prancha 01"), legends, package names, years, code.
- Space Grotesk stays **only inside the logo files** (outlined). It is not used as a web font.
- Downloads come from the OFL releases on Google Fonts / GitHub and are self-hosted as woff2.
- **Subsets:** woff2 with `unicode-range` U+0000–00FF, U+0131, U+0152–0153, U+02C6, U+2010–2027, U+20AC. Test render: "Ação, Opções, Avaliação, Educação — “acesso” · 2025".
- `@font-face` uses **relative** URLs (`../fonts/x.woff2`), because the CSS is served from `/acessooportunidades/css/`. Preload links use `relURL`.
- **Scale:** base 17 px, ratio 1.25, `clamp()` for h1 (Sass `min`/`max` with mixed units breaks libsass). Body line-height 1.6, measure ≤ 70ch.
- **Known trade-off:** an all-sans pairing reads less "editorial" than the serif pairings on the reference sites. Generous whitespace, a large type scale and hairline rules carry the editorial feel instead.

### 1.4 Brand devices
- **Street gaps:** card grids are separated by 6 px gutters in the surface colour, echoing the white streets inside the mark. This is the signature device.
- **Hex texture:** a faint H3 grid. On dark it is white at about 5%; on paper, navy at about 4%. Used only in the hero and the 404 page.
- **Markers:** a navy 6 px square bullet and a navy 3 px rule above section headings. The orange origin cell is **not** cut out of the mark (README: orange is "never a standalone mark").
- **Shape and depth:** 4 px radius, no shadows.
- **Photography:** team photos as 1:1 crops in full colour, on a neutral background. Over photos, use `aop-lab_mark_on-dark-square.svg` as a tile, or a dark scrim. Never mono-white directly on a photo.
- **Icons:** Lucide, as inline SVG, self-hosted, 1.5 px stroke, `currentColor`. This replaces the Font Awesome kit.
- **Motion:** 150–200 ms ease-out on hover and focus only. No parallax. Everything animated respects `prefers-reduced-motion`, including the `gif_cidades.gif` on the current home page: a static poster frame is shown when reduced motion is on.

### 1.5 Logo application (the files in `exports/` are copied, never edited)
- **Header:** set the language-level `logo` in `config/_default/languages.toml` to `img/brand/aop-lab_horizontal_color.svg` (EN) or `…horizontal-pt_color.svg` (PT). `navbar.html` already reads it. The SVGs need explicit `width`/`height`, because `_nav.scss` sets `width:auto`.
- **Clear space and size:** the full lockup at ≥ 240 px wide needs about 118 px of header height including clear space. So:
  - **at the top of the page**, the header is tall (about 120 px) and shows the full lockup;
  - **on scroll**, it compacts to about 72 px and shows the **plain mark at 48 px**;
  - **on mobile**, it always shows the plain mark at 48 px.

  "AOP Lab" is never set as live HTML text next to the mark, because that would create an unofficial lockup.
- **Footer:** `*_reversed.svg` on `#001D2C`, plus the Ipea logo `logo_Ipea_Branco_PNG.png`. Check its placement against Ipea / gov.br rules (item O3).
- **Favicons:** override the theme's mechanism, don't add to it:
  - overwrite `static/img/icon-32.png`, `icon-192.png` and `icon-512.png` from `exports/favicon/lab/`;
  - override `layouts/partials/site_head.html` to swap in `favicon.svg`, `favicon.ico` and `apple-touch-icon` instead of adding extra links;
  - override `layouts/index.webmanifest` using `relURL`, which fixes today's broken `../img/icon-192.png`.

  The `site.webmanifest` from the exports is **not** used.
- **OG image:** `social/aop-lab_og[-pt]_1200x630.png` via `sharing_image` per language. `og:image` must be an absolute URL: the overridden `site_head` prefixes `https://www.ipea.gov.br`, because baseurl has no host.

### 1.6 Voice and naming
- "AOP Lab" replaces "AOP-Lab" in menus and descriptive text. **Award and agreement names stay as issued** (for example in `accomplishments.md`). The replacements across 10 files are listed for approval (track B).
- The PT long form follows the PT lockup: "Lab de Acesso a Oportunidades". Fix the EN title typo "Access to Oport**u**nities". Title changes are noted as an SEO change.

### 1.7 Brand guide
`docs/brand/README.md`: tokens with their ratios, type, logo rules, do/don't, data-viz palettes. It links to `exports/usage_sheet.png`.

## 2. Site architecture

**Nav:** compacting header (see §1.5) with:
- the items Sobre/About · Projetos · Explore · Dados · Publicações · Software · Equipe;
- **search** (kept; it is on the live site);
- a **language switch** that links to the translated page (`.Translations`, falling back to the language home), with `hreflang`/`lang` and the visible label "EN"/"PT" instead of the flag images;
- `aria-current="page"` and a navy 3 px bar on the active item.

A `--nav-h` CSS variable drives the scroll offset and the map iframe offset.

**Home page:** 6 sections, ordered for planners first, then package users, then researchers.
1. **Hero** (full-bleed `#001D2C`).
   - Mission line in Space Grotesk (wording O1) with one paragraph.
   - Calls to action: *Explore o mapa*, *Baixe os dados*.
   - Right side: a static H3 map (SVG or WebP under 150 KB, explicit width and height). Alt text describes what it shows. The caption gives city, indicator and source, plus a link to the data.
2. **What is access to opportunities + about.** A 3-column plain-language explainer (from the current `1-hero.md`) merged with a key-value line: based at Ipea · led by · methods · funded by.
3. **Data & tools.** aopdata featured first (teal component), then a sticker grid of packages with street-gap gutters. Language tags are in mono, and links go to `ipea.github.io/<pkg>` after each URL is tested.
4. **Latest publications.** 4 items, lab members in bold, DOI, type tag. Software entries (`publication_types "0"`) are excluded.
5. **Projects.** 4 compact cards: title, years, partner. They use the cleaned front matter from track B.
6. **Partners.** Logos in full colour (no greyscale-on-hover, which hides information from keyboard and touch users), each with alt text. They are read from `equipe/parceiros.md` and moved to a data file in track B.

The stats row is dropped: the numbers are unconfirmed and would ship as placeholders. It can return later as build-time counts.

**Inner templates**
- **Publications:** restyle the theme's existing isotope filter (`section/publication.html:21-59`); don't rebuild it. The type map is 2 Journal, 4 Report, 3 Preprint, 5 Book, 6 Chapter (to confirm against `data/publication_types.toml`).
- **Software detail:** product pattern with the sticker, 3 numbered features and an install line.
- **Equipe:** 4-column photo grid. All 16 authors have avatars, so there are no initials tiles. Former collaborators go in a list.
- **Project detail:** key-value sidebar plus body.
- **Explore:** `layouts/maps/map.html` and `site_head_map.html` change together. The iframe gets `top: var(--nav-h)` and `title="Mapa interativo de acesso a oportunidades"`, and `baseof`'s `data-offset="70"` is synced.

## 3. Third-party requests and privacy (Ipea gov.br)
Today the site calls Google Fonts, `kit.fontawesome.com`, cdnjs and jsdelivr (`site_head.html:8`, `data/assets.toml`), plus Google Analytics `G-7NCSCZ68YX` (`params.toml:267`).
- Self-host jQuery, isotope and highlight.js under `static/vendor/`, via an override of `data/assets.toml` or `site_head`.
- Drop Font Awesome and academicons, which Lucide replaces.
- The theme font file sets `google_fonts = ""`, so no Google link is emitted.
- **GA is Rafa's or Ipea's decision (O2):** keep it as is, add a consent banner, or remove it. Until decided, it stays untouched and is documented as the single declared third party.

## 4. Implementation (overrides in `layouts/`, theme folder untouched)

> Caveat: `themes/hugo-academic/` already has site-specific edits: the `site_footer.html` hardcoded paths and `#10607E`, the `navbar.html:134` flags, and Font Awesome updates. Overrides start by **copying those customised files**, not upstream 4.6.3.

0. **Mockups first (gate).** Before any template code, produce mockups and get Rafa's OK:
   - inline visuals, plus standalone HTML/PNG saved to `quality_reports/mockups/` (rendered in the browser pane and screenshotted at 1440 / 375);
   - pages: the Atlas home (desktop and mobile), the header and nav states, and one inner page each for publications, software and team;
   - the map hero built from a real aopdata export (Fortaleza CMATT60) rather than synthetic hexagons.

   No Hugo build or SCSS work starts until the mockups are approved. Every later visual change also goes through a mockup.
1. **Branch:** `git switch -c major_redesign` from the current HEAD. Every commit, merge and push waits for Rafa's OK (git-consent rule).
2. **Theme hooks:**
   - `data/themes/aop.toml`: `light = true` (required, or the dark branch applies), `primary`, `menu_primary`, `menu_text`, `menu_text_active`, `menu_title`, `home_section_odd`, `home_section_even`.
   - `data/fonts/aop.toml`: `heading_font`, `body_font`, `nav_font`, `mono_font`, with `google_fonts` empty.
   - `params.toml`: `theme = "aop"`, `font = "aop"`, and remove the demo placeholders (Stanford address, test email, demo contact links).
3. **SCSS:** `custom.scss` becomes an entry file that imports the partials `_tokens`, `_type`, `_base`, `_nav`, `_hero`, `_cards`, `_footer` and `_map`, resolved through Hugo assets. Smoke-test the nested imports on the first build. Delete `static/css/custom.css`, which is not linked anywhere.
4. **Partial overrides:** `site_head.html` (favicons, OG absolute URL, fonts, vendor assets), `navbar.html`, `site_footer.html`, `widget_page.html` (adds a `full_width` param so the hero can bleed), and `index.webmanifest`.
5. **New widgets** in `layouts/partials/widgets/`: `aop_hero`, `explainer`, `tools_grid`, `pub_latest`, `project_cards` and `partners`. `pub_latest` and `project_cards` reuse the logic of the theme's `pages` widget. PT and EN home front matter stay parallel.
6. **Assets:** brand SVGs go in `static/img/brand/` and the fonts in `static/fonts/`. Old logos are removed in a separate, later commit after sign-off.
7. **Commit order** (each needs Rafa's OK):
   1. hooks + tokens + type + head, navbar and footer (the shell, including the footer, so inline Roboto and colours don't survive);
   2. home;
   3. tools / software;
   4. publications;
   5. team and projects;
   6. explore / map;
   7. brand guide;
   8. track-B content commits, kept separate from the identity commits.

## 5. Track B: content clean-up the templates need (each item listed for approval before editing)
- Projects: fix the invalid date `"2024-15-01"` in `content/{pt,en}/project/3_act_uber_2021-2023/index.md`, and fill in `summary`, years, partner and image for the 4 projects.
- Publications: fix `publication_types "21"` in `2023_EPB_special_issue…` and `2025_CEUS_special_issue…`, after confirming the intended type.
- Software: add `name:` and `sticker:` front matter. The titles today are raw `<img>` tags with hardcoded `/acessooportunidades/` paths. Alt text becomes "<pkg> logo". The aopdata sticker becomes the new `exports/aopdata/logo.png`.
- Partners: a `data/partners.yaml` with name, logo and URL. Convert the JPG logos with backgrounds (`logo_uber.jpg`, `logo_itdp_short.jpg`) to transparent PNG or SVG.
- "AOP-Lab" → "AOP Lab": a per-line list across 10 files, with award and agreement names excluded.
- Stale `ipeagit.github.io` links: test each one, then move it to `ipea.github.io/<pkg>`.

## 6. Verification
- **Build:**
  - `C:/Users/rafap/AppData/Roaming/Hugo/0.84.1/hugo.exe server --baseURL http://localhost:1313/acessooportunidades/ --path-warnings --i18n-warnings` (the full URL avoids Git Bash's `/` rewrite);
  - add a `.claude/launch.json` entry for the browser pane.
- **URL parity:** before any change, build `public/` from master into the scratchpad and save the list of output paths and `sitemap.xml`. Diff that against the branch build; no URL may disappear.
- **Links:** crawl localhost for broken internal links. `--path-warnings` only catches duplicate paths.
- **Visual:** screenshots of home, software, publications, team, project and map pages at 1440, 768 and 375 px, in PT and EN, including the header in both its top and compact states. Review with the `ui-design-review:ui-review` skill.
- **Accessibility:**
  - axe/Lighthouse on 5 templates with 0 serious issues, plus the `design:accessibility-review` pass at AA;
  - a keyboard pass covering focus on light and dark bands, the language switch and search;
  - a reduced-motion check;
  - a color-palette WCAG/APCA audit of every token pair and both map ramps, with the ratios recorded in the brand guide.
- **Brand compliance:**
  - logo minimum sizes and clear space measured in the browser;
  - no orange used as text, standalone shape or sole state cue;
  - reversed artwork only on `#001D2C`;
  - teal and amber only inside the aopdata component.
- **Network:** the DevTools request list shows only first-party requests plus whatever O2 declares. Fonts load from `/acessooportunidades/fonts/`, favicons and the manifest resolve under the sub-path, and `og:image` is absolute (paste-test in a link-preview validator).
- **Portuguese glyphs:** the test sentence from §1.3 renders in all three faces.
- **Rollback:** master is untouched until Rafa approves a merge. Within the branch, the shell commit can be reverted alone, because the theme hooks are one-line switches (`theme = "minimal"` to go back).
- **Session log:** `quality_reports/session_logs/2026-12-14_major-redesign.md`.

## Open items (defaults apply if unanswered)
- **O1** Hero mission line, PT and EN. Default: "Quem chega onde, e em quanto tempo." / "Who can reach what, and how fast." Rafa edits.
- **O2** Google Analytics. Default: unchanged and documented. Rafa or Ipea decide between consent and removal.
- **O3** Ipea logo placement rules and the footer social links (Ipea's or the lab's own accounts). Default: keep the current Ipea social links and put the Ipea logo in the footer.
- **O4** Hero map city and indicator. Default: Fortaleza, CMATT60 jobs by public transport, from aopdata.
- Deploy to Ipea's server is out of scope (see memory).

## Review log (2026-12-14, round 1)
Three adversarial reviewers returned 6 critical and 16 major findings. The critical claims were spot-checked in the repo and all are grounded: GA tag, the bad date, the Font Awesome kit and Google Fonts in `site_head`, the container wrapper in `widget_page`, and the "never a standalone mark" rule. All of them are addressed above. Deferred on purpose: dark mode, a serif pairing, and a stats row.
