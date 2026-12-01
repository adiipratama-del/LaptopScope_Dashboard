import streamlit as st

from src.components.layout import apply_design_system, navbar
from app_pages.analytical_journey import (
    project_overview,
    data_overview,
    eda,
    preprocessing,
    modeling,
    key_insights,
    conclusion,
)
from app_pages.interactive_tools import (
    laptop_comparison,
    laptop_finder,
    cluster_explorer,
)

st.set_page_config(
    page_title="Laptop Analytics Dashboard",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_design_system()

journey_pages = {
    "Project Overview": st.Page(
        project_overview.render,
        title="Project Overview",
        icon=":material/home:",
        url_path="project-overview",
    ),
    "Data Overview": st.Page(
        data_overview.render,
        title="Data Overview",
        icon=":material/table_chart:",
        url_path="data-overview",
    ),
    "Exploratory Data Analysis": st.Page(
        eda.render,
        title="Exploratory Data Analysis",
        icon=":material/monitoring:",
        url_path="eda",
    ),
    "Data Preprocessing": st.Page(
        preprocessing.render,
        title="Data Preprocessing",
        icon=":material/cleaning_services:",
        url_path="data-preprocessing",
    ),
    "Modeling": st.Page(
        modeling.render,
        title="Modeling",
        icon=":material/psychology:",
        url_path="modeling",
    ),
    "Key Insights": st.Page(
        key_insights.render,
        title="Key Insights",
        icon=":material/lightbulb:",
        url_path="key-insights",
    ),
    "Conclusion & Recommendations": st.Page(
        conclusion.render,
        title="Conclusion & Recommendations",
        icon=":material/flag:",
        url_path="conclusion",
    ),
}

tool_pages = {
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
    "Cluster Explorer": st.Page(
        cluster_explorer.render,
        title="Cluster Explorer",
        icon=":material/hub:",
        url_path="cluster-explorer",
    ),
}

page = st.navigation(
    {
        "ANALYTICAL JOURNEY": list(journey_pages.values()),
        "INTERACTIVE TOOLS": list(tool_pages.values()),
    },
    position="hidden",
)

navbar(journey_pages, tool_pages)

page.run()