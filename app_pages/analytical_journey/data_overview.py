import streamlit as st
from src.components.layout import page_header, coming_soon


def render() -> None:
    page_header("Data Overview", "Ringkasan struktur, cakupan, dan kualitas dataset.")
    coming_soon("Data Overview")
