from pathlib import Path
import streamlit as st

from src.components.layout import navbar, inject_global_styles
from app_pages.analytical_journey import project_overview, eda, modeling, key_insights
from app_pages.interactive_tools import laptop_comparison, laptop_finder


st.set_page_config(
    page_title="LAPTOPSCOPE | Discover More. Choose Smarter.",
    page_icon=str(Path(__file__).resolve().parent / "assets" / "images" / "laptopscope-icon.png"),
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_global_styles()

overview_page = st.Page(
    project_overview.render,
    title="Overview",
    icon=":material/home:",
    url_path="overview",
)

analysis_pages = {
    "Preprocessing & EDA": st.Page(
        eda.render,
        title="Preprocessing & EDA",
        icon=":material/monitoring:",
        url_path="preprocessing-eda",
    ),
    "Modeling": st.Page(
        modeling.render,
        title="Modeling",
        icon=":material/psychology:",
        url_path="modeling",
    ),
}

explore_pages = {
    "Laptop Comparison": st.Page(
        laptop_comparison.render,
        title="Laptop Comparison",
        icon=":material/compare:",
        url_path="laptop-comparison",
    ),
    "Laptop Finder": st.Page(
        laptop_finder.render,
        title="Laptop Finder",
        icon=":material/search:",
        url_path="laptop-finder",
    ),
}

insights_page = st.Page(
    key_insights.render,
    title="Key Insights & Recommendations",
    icon=":material/lightbulb:",
    url_path="key-insights",
)

page = st.navigation(
    {
        "LAPTOPSCOPE": [
            overview_page,
            *analysis_pages.values(),
            *explore_pages.values(),
            insights_page,
        ]
    },
    position="hidden",
)

navbar(
    overview_page=overview_page,
    analysis_pages=analysis_pages,
    explore_pages=explore_pages,
    insights_page=insights_page,
    current_page=page,
)

page.run()
