import streamlit as st
from src.components.layout import page_header, coming_soon


def render() -> None:
    page_header("Modeling", "Pengelompokan laptop berdasarkan kemiripan spesifikasi.")
    coming_soon("Modeling")
