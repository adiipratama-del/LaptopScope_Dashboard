import streamlit as st
from src.components.layout import page_header, coming_soon


def render() -> None:
    page_header("Project Overview", "Exploring Laptop Specifications, Pricing, and Relative Value.")
    coming_soon("Project Overview")
