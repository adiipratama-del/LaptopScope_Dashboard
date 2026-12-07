# Phase 06 — Laptop Comparison
Stop Streamlit; extract patch into the project root and replace the page file. Keep earlier patches. Run `.\.venv\Scripts\python.exe -m streamlit run app.py`, open Explore > Laptop Comparison.

Native searchable dropdowns appear above the three-column results grid. The illustrations are generic, not model-specific. Scores are computed using the existing scoring.py and cached against the dataset. Relative Value Score uses a centered zero axis (−100 to +100). A missing score or tie does not produce a winner. The existing temporary PassMark threshold remains unchanged. No new dependencies. The original dataset and other pages are not modified.

Validated Python syntax and generation of comparison HTML using actual dataset and scenarios with available/missing/tied scores. Streamlit is not installed in the testing environment, so actual dropdown behavior and single-screen fit need local verification. Small screens may scroll; content is not clipped to force a fit.
