# Phase 05 — Modeling
Stop Streamlit (Ctrl+C), extract this patch into the project root and replace `app_pages/analytical_journey/modeling.py`. Add `assets/modeling.css`. Run ` .\.venv\Scripts\python.exe -m streamlit run app.py ` in PowerShell. Open Analysis > Modeling.

Requires Phase 03.1 branding/global styles (Phase 04 can remain installed). No new dependencies. Existing data, modeling/scoring modules, app.py, navbar and other pages are unchanged.

The existing cached `_model_results` runs K-Means with K=2; evaluation compares K=2–8. Four market segments use the global median price after clustering. Scatter uses the mean of four standardized features (not the Comparison score). Charts are SVG data-URI images, not interactive Plotly charts. The detail panels retain evaluation curves, table and methodology.

Validation: actual Excel data and original clustering function executed; Python compiled; static Chromium preview with simulated navbar tested at 1366×650, 1600×900, 1920×1080, no page or card overflow and no broken images; detail open/close smoke tested. Streamlit runtime and navigation not tested here. Smaller widths intentionally reflow and may scroll. Preview uses browser font fallback if remote fonts unavailable.
