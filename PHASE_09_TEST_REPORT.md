# Phase 09 — Final Testing & Polishing

Baseline: LAPTOPSCOPE_DRAFT1(1).zip, not the earlier draft.

## Changes

- Comparison: shorter selector strip, reduced art height, tighter table rows, score detail and insight spacing. All specification fields retained.
- Finder: compact native widget sizing, reduced recommendation art/card/chart height; full results and CSV popover moved inside filter panel. Filtering and sorting preserved.
- Insights: grid rows respect intrinsic content height, products list no longer shrinks into its caption, KPI icons use embedded SVG image data URI. Overview CTA links to default root page (`./`).
- Global CSS: removed overly broad Streamlit border-wrapper styling; native widget focus and actual page overflow remain available.
- README refreshed for six pages, current setup, deployment and limitations. Existing phase notes and historical modules retained to avoid breaking previous work.
- Added reproducible baseline regression script. No added third-party dependencies.

## Tests completed in analysis environment

- Python syntax compilation of primary source modules and regression script.
- Dataset shape 1,249 × 105; 1,200 valid Relative Value Scores; K=2; Silhouette 0.451197287; Asus Vivobook, budget ≤ Rp30 million, RAM ≥16 GB, storage ≥512 GB returns 11 laptops.
- Comparison verdict A/B, tie, missing score; Finder literal search, empty results, minimum specification filter, sorting-independent top relative value.
- HTML generation for all six pages and decoding of embedded images; top-level page CSS parsed without syntax errors.
- Chromium preview at 1600×840 and 1366×650: document width and height within simulated viewport for all six pages; no overlap between Top 3 list and following caption. Native controls and navbar were simulated; comparison used a selected high/low value pair and Finder used the 11-result filter. Browser test does not establish all possible names, user settings, or actual Streamlit dimensions.
- Integrity verification of final archive and unchanged original entries for dataset, src/analysis, src/data, .git, nested project.

## Not completed

Streamlit was not available in the analysis environment and installation failed. Regression calculations used a lightweight cache decorator stub. Native widget events, page navigation, actual runtime CSS, full viewport behavior, and Cloud deployment are not verified by this report. Python and package versions in the analysis environment differ from the user's local Python 3.14. No change to requirements version ranges without confirming the working environment. No claim of fully deployment-certified project.

## Manual runtime acceptance checklist

- [ ] Restart existing environment; open Chrome/Edge at 100% zoom. Test on at least two desktop viewport sizes.
- [ ] Overview: logo, images, four KPIs, both charts, project details and CTA.
- [ ] EDA: four detail panels, charts, heatmap and navigation to Modeling.
- [ ] Modeling: segment donut, scatter, evaluation gauge, method and evaluation details.
- [ ] Comparison: select two different laptop models, change each selection, same laptop, missing score, positive/negative RVS, full bottom panels visible.
- [ ] Finder: search Asus Vivobook with budget 30, RAM 16, storage 512; verify 11 matches. Test preset changes, literal special characters, empty results, sort and CSV download. Open full-result popover from left panel.
- [ ] Insights: no overlapping text in Top 3, three KPI icons, every CTA including Overview.
- [ ] Navbar: every menu and active state; fullscreen clicks; direct URL and refresh each page.
- [ ] No clipped content, unwanted outline or vertical/horizontal scrolling on intended desktop layouts. Small screens may scroll normally.
- [ ] Run regression script and `python -m pip check` locally.
- [ ] Deploy and repeat checks on hosted URL before declaring final release.
