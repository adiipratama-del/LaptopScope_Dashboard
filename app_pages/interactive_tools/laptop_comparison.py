import streamlit as st
from src.components.layout import page_header, coming_soon


def render() -> None:
    page_header("Laptop Comparison", "Bandingkan spesifikasi dan harga dua laptop.")
    coming_soon("Laptop Comparison")
