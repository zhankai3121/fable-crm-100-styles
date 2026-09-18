# Writing a CRM style sheet (`crm/styles/NNN.css`) and CRM prompt (`crm/prompts/NNN.md`)

One shared app — `crm/crm.html` + `crm/base.css` — is re-skinned by 100 style sheets, CSS-Zen-Garden style.
Each style translates the visual language of one source design prompt (`crm/source/NNN.txt`) onto the same CRM.
**Never edit `crm.html` or `base.css`.** Preview: `crm/crm.html?s=NNN#dashboard` (also `#customers`, `#pipeline`).

Reference implementations — read both before writing: `styles/001.css` (dark glass, animated fx layers)
and `styles/002.css` (brutalist, heavy overrides), with `prompts/001.md` as the prompt model.

## 1. What "translating a style" means

The source prompt often describes a landing page, a toy, a generative canvas or a scene — not an app UI.
Extract its **design system** and apply it to CRM components:

- exact palette hexes, type stacks, weights, tracking, casing;
- surface treatment (glass, paper, metal, CRT phosphor, ink wash, stained glass, neon…), border and shadow logic, corner shape;
- signature motifs and motion → painted into the `.fx` / `.fx-over` layers, pseudo-elements, chart styling, hover states.

A scene prompt (fireflies, snow globe, lighthouse) becomes an *ambient backdrop + matching chrome*: e.g. night-meadow
gradient with drifting glow dots behind translucent dark panels, firefly-yellow as the accent and chart glow.
The result must look unmistakably like that source at a glance, while staying a **usable, legible CRM**
(body text contrast ≥ 4.5:1 against its panel; decorative layers never obscure data).

## 2. File shape

```css
/* NNN · <Title> — <style name>
   <2–3 lines: the visual idea you extracted> */
:root { /* redefine tokens — see base.css :root for the full commented list */ }
/* bespoke rules on the hooks below */
```

Target 90–220 lines. Start from tokens (they already re-skin ~80%), then add the bespoke rules that make it distinctive.
A sheet that only changes tokens is **not acceptable** — every style needs fx-layer / pseudo-element / component work.

## 3. Hard rules

- Pure CSS. No `@import`, no external `url(...)`, no web fonts — **system font stacks only** (copy the stacks named in the source prompt). Inline `data:` URIs (SVG noise, patterns) are allowed.
- No layout breakage: do not change `.app` grid columns other than via `--side-w`; do not hide any component; do not set `display:none` on content.
  You may restyle freely (borders, transforms ≤ a few degrees, clip-paths, backgrounds, pseudo-elements).
- `.fx` (behind app, z-index 0) has three children `.fx-a .fx-b .fx-c` — absolutely positioned empty `<i>`s; you can also use their `::before/::after` (8 paintable boxes incl. `.fx` itself). `.fx-over` sits above everything with `pointer-events:none` — use for scanlines, grain, vignette; keep it subtle (≤ .25 opacity effect).
- Panels must stay readable over an animated backdrop: give `--surface` enough opacity or use `--blur`.
- Animations: `transform`/`opacity`/`filter`/`background-position` only, slow and ambient. Add a `@media (prefers-reduced-motion: reduce)` block if you animate with anything base.css's global rule would not already stop (it already kills all `animation`/`transition`, so usually nothing is needed).
- Status colours (`--ok --warn --danger --info` + `-soft`) must remain distinguishable from each other within your palette.
- Long titles: if you enlarge `--title-size` past ~44px add `white-space: nowrap` and make sure "Customers" fits beside the search + buttons at 1440px wide.

## 4. Hooks (all classes in crm.html)

Shell: `.app .sidebar .brand .brand-mark .brand-name .brand-sub .nav-label .nav .nav-item(.active) .nav-ico .nav-count .side-card .side-card-name .side-card-role .avatar`
Top: `.main .topbar .page-title .page-sub .search .search-ico .input .btn .btn-primary .btn-ghost(.active) .btn-sm .link`
Generic: `.view .panel .panel-head .panel-title .panel-sub .tabs .tab(.active) .tag .tag-ok .tag-warn .tag-danger .tag-info .tag-neutral`
Dashboard: `.kpis .kpi .kpi-label .kpi-value .kpi-foot .kpi-delta(.up/.down) .kpi-note .spark .spark-line .dash-grid .panel-chart .panel-stages .panel-deals .panel-feed .panel-tasks`
Chart (inline SVG, style with `stroke`/`fill`): `.chart .chart-grid line .chart-area .chart-line .chart-line-2 .chart-dot .chart-x .legend .legend-item .swatch .swatch-2`
Bars: `.bars .bar-row .bar-label .bar-track .bar .bar-accent .bar-val`
Table: `.table th td strong small .num .cell-user` · Feed: `.feed .feed-item(::before = rail) .feed-dot time` · Tasks: `.tasks .task(.done) .check .task-text`
Customers: `.toolbar .panel-table .table-customers .pager .pager-info .pager-btns`
Pipeline: `.board .col .col-head .col-title .col-count .col-sum .deal(.deal-hot) .deal-name .deal-co .deal-foot .deal-amt .progress > i`
Misc: `.stylebar` > `.style-select` (style switcher dropdown "NNN Title" in the topbar, right of "+ New deal"; labels from `crm/titles.js`), `html[data-view="dashboard|customers|pipeline"]` for per-view tweaks.

## 5. The CRM prompt (`crm/prompts/NNN.md`)

A self-contained English prompt (plain text, no markdown headings, 380–650 words) that someone could paste into a model to get
**a CRM in this style** — not a description of your CSS. Model it on `prompts/001.md`:

1. Opening sentence: single-file "Northwind CRM" in <style name> + the mood in one line + single-file/no-external-assets constraint.
2. The same Layout paragraph as 001.md (sidebar, top bar, three views: Dashboard / Customers / Pipeline with their components) — you may copy it verbatim.
3. Style paragraphs carrying the **concrete values from the source prompt** (hex colours, font stacks, sizes, radii, border widths, shadow recipes, animation timings) mapped onto CRM parts: atmosphere/backdrop, palette, surfaces, typography, data-viz, signature details, motion, responsive + reduced-motion.

Keep every hex code and font stack faithful to the source; do not invent a different palette.

## 6. Verify before reporting

```
python shots.py NNN [NNN…]            # writes crm/thumbs/NNN.jpg — then LOOK at each with the Read tool
python shots.py --view pipeline NNN   # spot-check at least the pipeline view for 2 of your styles
python build_crm.py --check NNN [NNN…]
```
Fix anything unreadable, overflowing, or generic-looking, and reshoot. Delete any `NNN-pipeline.jpg` / `NNN-customers.jpg` you created when done.
