import streamlit as st

def page_header(title: str, subtitle: str | None = None) -> None:
    st.title(title)
    if subtitle:
        st.caption(subtitle)

def coming_soon(feature_name: str) -> None:
    st.info(
        f"Modul **{feature_name}** masih berupa kerangka. "
        "Konten analisis akan ditambahkan setelah data dan spesifikasi fitur dikunci."
    )
