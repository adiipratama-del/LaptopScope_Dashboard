
import streamlit as st

def inject_global_styles():
    st.markdown(
        """
        <style>
        /* ===== GLOBAL BACKGROUND ===== */
        .stApp {
            background: #F1F6FD;
        }

        /* Hide default Streamlit navigation */
        [data-testid="stSidebarNav"] {
            display: none;
        }

        /* Hide sidebar when custom navigation is used */
        section[data-testid="stSidebar"] {
            display: none;
        }

        /* Remove default top padding */
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1440px;
        }

        /* ===== NAVBAR SURFACE ===== */
        .st-key-custom-navbar {
            background: rgba(255, 255, 255, 0.82);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            border: 1px solid rgba(255, 255, 255, 0.9);
            border-radius: 24px;
            box-shadow:
                0 8px 30px rgba(31, 72, 145, 0.07),
                0 2px 8px rgba(31, 72, 145, 0.04);
            padding: 0.6rem 1rem;
        }

        /* ===== BRAND ===== */
        .nav-brand-marker {
            display: none;
        }

        /* ===== NAVIGATION BUTTONS ===== */
        div[data-testid="stPageLink"] a {
            border-radius: 999px !important;
            padding: 0.55rem 0.9rem !important;
            transition: all 0.2s ease;
            text-decoration: none !important;
        }

        div[data-testid="stPageLink"] a:hover {
            background: rgba(120, 185, 249, 0.14) !important;
        }

        /* ===== POPOVER ===== */
        div[data-testid="stPopover"] button {
            border: none !important;
            background: transparent !important;
            border-radius: 999px !important;
            color: #526582 !important;
            transition: all 0.2s ease;
        }

        div[data-testid="stPopover"] button:hover {
            background: rgba(120, 185, 249, 0.16) !important;
            color: #0B2CB1 !important;
        }

        /* ===== GENERAL BUTTON ===== */
        .stButton button {
            border-radius: 999px;
            transition: all 0.2s ease;
        }

        /* ===== RESPONSIVE ===== */
        @media (max-width: 768px) {
            .block-container {
                padding-top: 1rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def apply_design_system():
    inject_global_styles()

def navbar(journey_pages, tool_pages):
    with st.container(key="custom-navbar"):
        cols = st.columns([2.5, 1, 1, 1, 1.2])

        # BRAND
        with cols[0]:
            st.html(
                """
                <div style="
                    display:flex;
                    align-items:center;
                    gap:10px;
                ">
                    <div style="
                        width:36px;
                        height:36px;
                        border-radius:50%;
                        background:linear-gradient(135deg,#1951FC,#78B9F9);
                        display:flex;
                        align-items:center;
                        justify-content:center;
                        color:white;
                        font-weight:700;
                        box-shadow:0 4px 12px rgba(25,81,252,.2);
                    ">
                        L
                    </div>

                    <span style="
                        font-weight:700;
                        color:#03195B;
                        font-size:15px;
                    ">
                        Laptop Analytics
                    </span>
                </div>
                """
            )

        # OVERVIEW
        with cols[1]:
            st.page_link(
                journey_pages["Project Overview"],
                label="Overview",
            )

        # ANALYSIS
        with cols[2]:
            with st.popover("Analysis"):
                for name, page in journey_pages.items():
                    if name not in ("Project Overview", "Key Insights"):
                        st.page_link(page, label=name)

        # EXPLORE
        with cols[3]:
            with st.popover("Explore"):
                for name, page in tool_pages.items():
                    st.page_link(page, label=name)

        # INSIGHTS
        with cols[4]:
            st.page_link(
                journey_pages["Key Insights"],
                label="Insights",
            )
            
def page_header(title: str, subtitle: str | None = None) -> None:
    st.title(title)
    if subtitle:
        st.caption(subtitle)


def coming_soon(feature_name: str) -> None:
    st.info(
        f"Modul **{feature_name}** masih berupa kerangka. "
        "Konten analisis akan ditambahkan setelah data dan spesifikasi fitur dikunci."
    )
