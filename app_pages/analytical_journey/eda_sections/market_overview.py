import streamlit as st
from src.components.layout import coming_soon


def render() -> None:
    st.subheader("Market Overview")
    coming_soon("Market Overview")
