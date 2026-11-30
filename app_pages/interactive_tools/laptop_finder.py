import streamlit as st
from src.components.layout import page_header, coming_soon


def render() -> None:
    page_header("Laptop Finder", "Temukan laptop berdasarkan filter spesifikasi dan anggaran.")
    coming_soon("Laptop Finder")
