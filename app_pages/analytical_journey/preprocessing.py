import streamlit as st
from src.components.layout import page_header, coming_soon


def render() -> None:
    page_header("Data Preprocessing", "Tahapan persiapan data sebelum analisis.")
    coming_soon("Data Preprocessing")
