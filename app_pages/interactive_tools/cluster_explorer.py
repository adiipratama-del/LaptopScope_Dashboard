import streamlit as st
from src.components.layout import page_header, coming_soon


def render() -> None:
    page_header("Cluster Explorer", "Eksplorasi kelompok laptop berdasarkan spesifikasi.")
    coming_soon("Cluster Explorer")
