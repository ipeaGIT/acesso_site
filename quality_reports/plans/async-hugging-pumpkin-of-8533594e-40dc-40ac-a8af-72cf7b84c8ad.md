# Data page (`/dados/`) redesign — build concept D "Seletor" with a year dropdown

**Status:** DRAFT — Rafa picked **D · Seletor** (2026-12-16), with the year control as a dropdown.

## Context
`content/{pt,en}/dados/dados.md` is one Academic "blank" widget built from nested HTML/markdown tables,
`<font>` tags, spacer `<img width=…>` hacks and Font Awesome icons. It looks outdated and doesn't match the approved
**Atlas** direction (branch `major_redesign`). Five concepts were mocked up (`quality_reports/mockups/dados_{a..e}.html`,
PNGs in `mockups/png/`); Rafa chose **D · Seletor**: pick tema → modo → ano, get one file plus the equivalent R line.

Rafa's constraint: **many more years are coming, and each dataset has different years.** So the year control is a
dropdown fed by the data, not a fixed row of pills.

## Design (revised D)
- **1 Tema** — four cards with hex thumbnails (Acessibilidade, Uso do solo, População, Grade H3); the card subtitle shows
  the range from data ("2017–2019", "2010", "GeoPackage").
- **2 Modo** — pills (A pé e bicicleta · Transporte público · Automóvel). Shown only for Acessibilidade; hidden otherwise.
- **3 Ano** — `<select>` listing **only the years that exist for the chosen tema + modo**, newest first, newest selected by
  default. Announced years without files ("2022 — em breve") appear as disabled options. Hidden for Grade H3 (no year).
  If a mode change removes the selected year, fall back to the newest available year and say so in a short hint.
- **Seu arquivo** card — filename, conteúdo, cobertura, formato, big "Baixar CSV" button, the matching
  `read_access()/read_landuse()/read_population()/read_grid()` line, links to dictionary + GitHub.
- **Todos os arquivos** (collapsed `<details>`) — scales with years: one row per dataset/mode, years as compact inline links
  (newest first). Doubles as the no-JS fallback (open by default when JS is off).
- Citations as Atlas bibliography rows (TD 2772, TD 2800), as in the mockup.

## Steps
0. **Mockup gate:** after approving this plan, update `mockups/dados_d.html` with the dropdown (plus an example with
   extra years to show it scales) and re-render the PNG — show it to Rafa before any Hugo work.
1. Work on a branch off `major_redesign` (Atlas theme hooks live there).
2. **Data** `data/datasets.yaml` — the single source of truth: per dataset/mode → name/sub pt+en, R function + args,
   `files: {2019: aop_access_publictransport_2019_v2.csv, …}`, optional `soon: [2022]`. Adding a year = one line.
   Same pattern as `data/software.yaml` + widget `aop_software_index`.
3. **Widget** `layouts/partials/widgets/aop_data.html` — renders the builder, the full list and the citations; emits the
   dataset table as JSON (`jsonify`) in a `<script type="application/json">` for the picker.
4. **JS** `assets/js/aop-data.js` (small vanilla script, bundled like `assets/js/aop.js`) — updates mode visibility,
   rebuilds the year `<select>`, updates the result card and the R snippet.
5. **Content** `content/{pt,en}/dados/0-dados.md` (widget = "aop_data", kicker/lede for the page head via
   `layouts/widget_page/single.html`); set old `dados.md` `active = false`. UI strings in `i18n/{pt,en}.yaml`.
6. **SCSS** `assets/scss/aop/_data.scss` (port of section D of `mockups/assets/dados.css`), imported in `assets/scss/custom.scss`;
   inline SVG mode icons instead of Font Awesome. Mobile ≤900px: steps stack above the result card, tema cards 2×2.

## Verification
- Hugo `C:/Users/rafap/AppData/Roaming/Hugo/0.84.1/hugo.exe` build; URL parity vs baseline (1060 paths, 0 missing).
- HEAD-check every file URL generated from `data/datasets.yaml` (expect 200).
- Browser pane, PT + EN, 1440 and 390 px: click through every tema/modo/ano combination; year list matches the YAML;
  no-JS view shows the full list; keyboard/focus works on cards, pills and the select.
- `ui-design-review:ui-review` pass on the built page.
- No commit without Rafa's explicit OK.
