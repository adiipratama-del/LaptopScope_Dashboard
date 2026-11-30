import streamlit as st
from src.components.layout import page_header, coming_soon


def render() -> None:
    page_header("Key Insights", "Temuan utama dari eksplorasi dan analisis.")
    coming_soon("Key Insights")
