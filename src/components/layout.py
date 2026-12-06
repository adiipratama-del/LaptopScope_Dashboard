import streamlit as st


def inject_global_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

        :root {
            --ls-navy: #10265C;
            --ls-blue: #245BDB;
            --ls-blue-light: #78B9F9;
            --ls-ice: #EAF2FF;
            --ls-surface: rgba(255, 255, 255, 0.88);
            --ls-border: rgba(69, 125, 224, 0.22);
            --ls-muted: #667792;
        }

        html, body, [class*="css"] {
            font-family: 'DM Sans', sans-serif;
        }

        .stApp {
            background:
                radial-gradient(ellipse at 12% 0%, rgba(120, 185, 249, 0.16), transparent 34%),
                radial-gradient(ellipse at 92% 12%, rgba(36, 91, 219, 0.08), transparent 30%),
                linear-gradient(145deg, #F8FAFF 0%, #F1F6FD 52%, #F7FAFF 100%);
            color: var(--ls-navy);
        }

        [data-testid="stSidebarNav"],
        section[data-testid="stSidebar"] {
            display: none;
        }

        .block-container {
            max-width: 1600px;
            padding-top: 1.15rem;
            padding-bottom: 1.1rem;
            padding-left: clamp(1rem, 3vw, 2.8rem);
            padding-right: clamp(1rem, 3vw, 2.8rem);
        }

        h1, h2, h3,
        [data-testid="stHeader"] h1,
        .ls-display,
        .ls-section-title {
            font-family: 'Space Grotesk', sans-serif !important;
            letter-spacing: -0.035em;
            color: var(--ls-navy);
        }

        h1 {
            font-size: clamp(1.8rem, 2.6vw, 2.45rem) !important;
            font-weight: 700 !important;
        }

        h2 {
            font-size: clamp(1.35rem, 1.9vw, 1.75rem) !important;
            font-weight: 650 !important;
        }

        h3 {
            font-size: clamp(1.08rem, 1.4vw, 1.3rem) !important;
            font-weight: 600 !important;
        }

        p, label, .stMarkdown, .stCaption, [data-testid="stMetricLabel"] {
            font-family: 'DM Sans', sans-serif;
        }

        .st-key-custom-navbar {
            background: linear-gradient(110deg, rgba(255,255,255,0.96), rgba(245,249,255,0.88));
            border: 1px solid rgba(255,255,255,0.96);
            border-radius: 20px;
            box-shadow:
                0 10px 32px rgba(31,72,145,0.075),
                0 2px 8px rgba(31,72,145,0.035),
                inset 0 1px 0 rgba(255,255,255,0.95);
            padding: 0.42rem 0.8rem;
            margin: 0 auto 1.1rem auto;
            max-width: 1120px;
        }

        .ls-brand {
            display: flex;
            align-items: center;
            gap: 0.62rem;
            min-height: 2.5rem;
            white-space: nowrap;
        }

        .ls-brand-mark {
            width: 2rem;
            height: 2rem;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            border-radius: 50%;
            color: #fff;
            font: 700 1rem 'Space Grotesk', sans-serif;
            background: linear-gradient(135deg, #1748D5 0%, #4388F4 58%, #91C8FF 100%);
            box-shadow: 0 4px 12px rgba(36,91,219,0.24);
        }

        .ls-brand-name {
            color: #10265C;
            font: 700 1.02rem 'Space Grotesk', sans-serif;
            letter-spacing: -0.035em;
        }

        .st-key-custom-navbar [data-testid="stPageLink"] a {
            display: flex;
            justify-content: center;
            border-radius: 999px !important;
            padding: 0.48rem 0.78rem !important;
            color: #536784 !important;
            font-size: 0.84rem;
            font-weight: 600;
            text-decoration: none !important;
            transition: background 160ms ease, color 160ms ease, box-shadow 160ms ease;
        }

        .st-key-custom-navbar [data-testid="stPageLink"] a:hover {
            background: linear-gradient(110deg, rgba(120,185,249,0.18), rgba(36,91,219,0.09)) !important;
            color: #1748B8 !important;
        }

        .st-key-custom-navbar [data-testid="stPopover"] button {
            border: 0 !important;
            border-radius: 999px !important;
            background: transparent !important;
            color: #536784 !important;
            font-size: 0.84rem;
            font-weight: 600;
            padding: 0.48rem 0.78rem !important;
            transition: background 160ms ease, color 160ms ease;
        }

        .st-key-custom-navbar [data-testid="stPopover"] button:hover {
            background: linear-gradient(110deg, rgba(120,185,249,0.18), rgba(36,91,219,0.09)) !important;
            color: #1748B8 !important;
        }

        [data-testid="stPopoverBody"] {
            border: 1px solid var(--ls-border);
            border-radius: 14px;
            box-shadow: 0 12px 30px rgba(31,72,145,0.12);
            padding: 0.45rem;
        }

        .stButton button,
        .stDownloadButton button {
            border-radius: 999px;
            transition: all 160ms ease;
        }

        [data-testid="stMetric"] {
            background: rgba(255,255,255,0.68);
            border: 1px solid rgba(69,125,224,0.12);
            border-radius: 15px;
            padding: 0.75rem 0.9rem;
        }

        @media (max-width: 900px) {
            .block-container {
                padding-top: 0.8rem;
            }
            .st-key-custom-navbar {
                padding: 0.35rem 0.5rem;
            }
            .ls-brand-name {
                font-size: 0.9rem;
            }
        }

        @media (max-width: 640px) {
            .block-container {
                padding-left: 0.75rem;
                padding-right: 0.75rem;
            }
            .ls-brand-name {
                display: none;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def apply_design_system() -> None:
    inject_global_styles()


def navbar(
    overview_page,
    analysis_pages: dict,
    explore_pages: dict,
    insights_page,
) -> None:
    with st.container(key="custom-navbar"):
        cols = st.columns([2.35, 1, 1, 1, 0.95], vertical_alignment="center")

        with cols[0]:
            st.html(
                """
                <div class="ls-brand">
                    <span class="ls-brand-mark">L</span>
                    <span class="ls-brand-name">LAPTOPSCOPE</span>
                </div>
                """
            )

        with cols[1]:
            st.page_link(overview_page, label="Overview", icon=":material/home:")

        with cols[2]:
            with st.popover("Analysis", icon=":material/analytics:"):
                for label, page in analysis_pages.items():
                    st.page_link(page, label=label)

        with cols[3]:
            with st.popover("Explore", icon=":material/travel_explore:"):
                for label, page in explore_pages.items():
                    st.page_link(page, label=label)

        with cols[4]:
            st.page_link(insights_page, label="Insights", icon=":material/lightbulb:")
            

def page_header(title: str, subtitle: str | None = None) -> None:
    st.title(title)
    if subtitle:
        st.caption(subtitle)


def coming_soon(feature_name: str) -> None:
    st.info(
        f"Modul **{feature_name}** masih berupa kerangka. "
        "Konten analisis akan ditambahkan setelah data dan spesifikasi fitur dikunci."
    )
