import streamlit as st
from src.components.layout import page_header, coming_soon

from .eda_sections import (
    market_overview,
    price_specification,
    specification_relationship,
    brand_technology_trends,
)

def render() -> None:
    page_header(
        "Exploratory Data Analysis",
        "Eksplorasi distribusi, hubungan, dan pola pada data laptop.",
    )
    tabs = st.tabs([
        "Market Overview",
        "Price & Specification",
        "Specification Relationship",
        "Brand & Technology Trends",
    ])
    section_modules = [
        market_overview,
        price_specification,
        specification_relationship,
        brand_technology_trends,
    ]
    for tab, module in zip(tabs, section_modules):
        with tab:
            module.render()
