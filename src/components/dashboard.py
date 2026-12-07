"""Shared dashboard helpers; migrated without changing calculations."""
from __future__ import annotations


import html


import pandas as pd


import streamlit as st


from src.data.loader import get_laptop_data, load_laptop_data


from src.analysis.modeling import run_clustering


NAVY = "#03195B"


BLUE = "#1951FC"


SKY = "#3781FC"


PALE = "#CBE9FD"


MUTED = "#526583"


BORDER = "#DCE7F5"


COLORS = ["#0B2CB1", "#1951FC", "#3781FC", "#78B9F9", "#8575DB"]


def _money(value, compact=False):
    if pd.isna(value):
        return "—"
    value = float(value)
    if compact:
        if abs(value) >= 1_000_000:
            return f"Rp{value / 1_000_000:,.1f} jt".replace(",", "X").replace(".", ",").replace("X", ".")
    return "Rp" + f"{value:,.0f}".replace(",", ".")


def _number(value):
    return f"{int(value):,}".replace(",", ".")


def _data():
    df = get_laptop_data()
    if df is None or df.empty:
        st.error("Dataset tidak ditemukan atau tidak berisi data. Periksa folder data/raw.")
        st.stop()
    return df.copy()


def _raw():
    try:
        return load_laptop_data()
    except FileNotFoundError as exc:
        st.error(str(exc))
        st.stop()


def _page_title(kicker, title, subtitle):
    st.markdown(
        f'<div class="ls-kicker">{html.escape(kicker)}</div>'
        f'<div class="ls-page-title">{html.escape(title)}</div>'
        f'<div class="ls-subtitle">{html.escape(subtitle)}</div>',
        unsafe_allow_html=True,
    )


def _section(title, note=None):
    st.markdown(
        f'<div class="ls-section">{html.escape(title)}</div>'
        + (f'<div class="ls-note">{html.escape(note)}</div>' if note else ""),
        unsafe_allow_html=True,
    )


def _card(content, extra_class=""):
    st.markdown(f'<div class="ls-card {extra_class}">{content}</div>', unsafe_allow_html=True)


def _style_fig(fig, height=280):
    fig.update_layout(
        height=height,
        margin=dict(l=12, r=12, t=38, b=12),
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255,255,255,0)",
        font=dict(family="DM Sans, sans-serif", color=NAVY, size=12),
        title=dict(font=dict(family="DM Sans, Arial, sans-serif", size=14, color=NAVY), x=0.02),
        colorway=COLORS,
        showlegend=False,
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=BORDER, tickfont=dict(size=11))
    fig.update_yaxes(showgrid=True, gridcolor="#DCE7F5", zeroline=False, tickfont=dict(size=11))
    return fig


def _flow(items):
    cells = []
    for i, (title, detail) in enumerate(items):
        cells.append(
            f'<div class="ls-flow-card"><div class="ls-flow-num">{i+1:02}</div>'
            f'<div class="ls-flow-title">{html.escape(title)}</div>'
            f'<div class="ls-flow-detail">{html.escape(detail)}</div></div>'
        )
    st.markdown('<div class="ls-flow">' + ''.join(cells) + '</div>', unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def _model_results(df):
    return run_clustering(df, n_clusters=2)


def _laptop_options(df):
    names = df["nama_laptop"].fillna("Laptop tanpa nama").astype(str)
    return names.tolist()

