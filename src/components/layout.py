from pathlib import Path
import base64
import streamlit as st


def inject_global_styles() -> None:
    css_path = Path(__file__).resolve().parents[2] / "assets" / "styles.css"
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def apply_design_system() -> None:
    inject_global_styles()


def navbar(
    overview_page,
    analysis_pages: dict,
    explore_pages: dict,
    insights_page,
    current_page=None,
) -> None:
    # Keep native navigation so deep links and reruns still work.
    def active_key(name, active):
        return f"nav-{'active' if active else 'idle'}-{name}"

    current = getattr(current_page, "url_path", None)
    def selected(target):
        return current_page is not None and current == target.url_path

    with st.container(key="custom-navbar"):
        cols = st.columns([2.65, 1.05, 1.05, 1.05, 1.0], gap="small", vertical_alignment="center")
        with cols[0]:
            logo_path = Path(__file__).resolve().parents[2] / "assets" / "images" / "laptopscope-logo.png"
            logo = base64.b64encode(logo_path.read_bytes()).decode("ascii")
            st.html(f'<div class="ls-brand"><img class="ls-official-logo" src="data:image/png;base64,{logo}" alt="LAPTOPSCOPE"/></div>')
        with cols[1], st.container(key=active_key("overview", selected(overview_page))):
            st.page_link(overview_page, label="Overview", icon=":material/home:")
        with cols[2], st.container(key=active_key("analysis", any(selected(p) for p in analysis_pages.values()))):
            with st.popover("Analysis", use_container_width=True):
                for label, target in analysis_pages.items():
                    st.page_link(target, label=label)
        with cols[3], st.container(key=active_key("explore", any(selected(p) for p in explore_pages.values()))):
            with st.popover("Explore", use_container_width=True):
                for label, target in explore_pages.items():
                    st.page_link(target, label=label)
        with cols[4], st.container(key=active_key("insights", selected(insights_page))):
            st.page_link(insights_page, label="Insights", icon=":material/bar_chart:")


def page_header(title: str, subtitle: str | None = None) -> None:
    st.title(title)
    if subtitle:
        st.caption(subtitle)


def coming_soon(feature_name: str) -> None:
    st.info(
        f"Modul **{feature_name}** masih berupa kerangka. "
        "Konten analisis akan ditambahkan setelah data dan spesifikasi fitur dikunci."
    )
