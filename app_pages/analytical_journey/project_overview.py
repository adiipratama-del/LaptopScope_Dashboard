
import textwrap
import streamlit as st


# =========================================================
# 1. GLOBAL STYLE
# =========================================================

def _inject_styles():
    st.markdown(
        textwrap.dedent(
            """
            <style>

            /* ================= GENERAL ================= */

            .overview-page {
                color: #163B68;
            }

            /* ================= HERO ================= */

            .overview-hero {
                position: relative;
                overflow: hidden;
                border-radius: 28px;
                padding: 3.2rem 3rem;
                margin: .4rem 0 2.8rem;
                background:
                    radial-gradient(
                        circle at 85% 10%,
                        rgba(95,166,255,.35),
                        transparent 35%
                    ),
                    linear-gradient(
                        125deg,
                        #F8FBFF 0%,
                        #EAF3FF 55%,
                        #DCEBFF 100%
                    );
                border: 1px solid #DFECFA;
            }

            .hero-label {
                display: inline-block;
                padding: .4rem .8rem;
                border-radius: 50px;
                background: rgba(255,255,255,.72);
                border: 1px solid #D6E7FA;
                color: #3978BE;
                font-size: .72rem;
                font-weight: 700;
                letter-spacing: .1em;
            }

            .overview-hero h1 {
                color: #123C75 !important;
                font-size: clamp(2.5rem, 5vw, 4.3rem);
                line-height: 1.08;
                letter-spacing: -.05em;
                margin: 1.25rem 0 .9rem;
            }

            .hero-lead {
                color: #285D99;
                font-size: clamp(1.05rem, 2vw, 1.35rem);
                font-weight: 600;
                line-height: 1.5;
                max-width: 760px;
            }

            .hero-copy {
                color: #62809F;
                font-size: .98rem;
                line-height: 1.8;
                max-width: 720px;
                margin-top: 1rem;
            }

            /* ================= SECTION HEADER ================= */

            .overview-section {
                margin: 2.7rem 0 1.25rem;
            }

            .section-kicker {
                color: #5796D2;
                font-size: .72rem;
                font-weight: 800;
                letter-spacing: .13em;
                text-transform: uppercase;
                margin-bottom: .4rem;
            }

            .section-title {
                color: #173F73;
                font-size: clamp(1.5rem, 2.6vw, 2.1rem);
                font-weight: 750;
                letter-spacing: -.035em;
                line-height: 1.25;
                margin: 0 0 .7rem;
            }

            .section-description {
                color: #6B86A2;
                font-size: .95rem;
                line-height: 1.75;
                max-width: 800px;
            }

            /* ================= BACKGROUND ================= */

            .background-card {
                border: 1px solid #DFEAF6;
                background: linear-gradient(145deg, #FFFFFF, #F7FAFE);
                border-radius: 20px;
                padding: 1.5rem;
                min-height: 180px;
                box-shadow: 0 8px 26px rgba(42,83,130,.045);
            }

            .background-card h3 {
                color: #24517F !important;
                font-size: 1.05rem;
                margin: 0 0 .65rem;
            }

            .background-card p {
                color: #64809B;
                font-size: .92rem;
                line-height: 1.75;
                margin: 0;
            }

            /* ================= OBJECTIVES ================= */

            .objective-card {
                border: 1px solid #E0EAF6;
                background: #FFFFFF;
                border-radius: 18px;
                padding: 1.35rem;
                min-height: 155px;
                box-shadow: 0 7px 22px rgba(46,91,144,.04);
            }

            .objective-number {
                color: #6BA9E5;
                font-size: .75rem;
                font-weight: 800;
                letter-spacing: .12em;
                margin-bottom: .6rem;
            }

            .objective-card h3 {
                color: #214D7B !important;
                font-size: 1rem;
                margin: 0 0 .5rem;
            }

            .objective-card p {
                color: #6D859E;
                font-size: .87rem;
                line-height: 1.65;
                margin: 0;
            }

            /* ================= JOURNEY PANEL ================= */

            .journey-panel {
                position: relative;
                overflow: hidden;
                border: 1px solid #DFEAF7;
                border-radius: 24px;
                padding: 2rem 1.2rem 1.6rem;
                background:
                    radial-gradient(
                        circle at 50% 50%,
                        rgba(216,235,255,.5),
                        transparent 65%
                    ),
                    linear-gradient(145deg, #FCFDFF, #F3F8FF);
            }

            .journey-subtitle {
                color: #7993AE;
                font-size: .82rem;
                margin-bottom: 1.5rem;
            }

            .journey-grid {
                display: grid;
                grid-template-columns: repeat(6, minmax(0, 1fr));
                gap: .65rem;
                position: relative;
            }

            .journey-step {
                position: relative;
                z-index: 2;
                min-width: 0;
            }

            /* Alternating layout */

            .journey-step:nth-child(even) {
                padding-top: 5.4rem;
            }

            .journey-step:nth-child(odd) {
                padding-bottom: 5.4rem;
            }

            /* ICON */

            .journey-icon {
                width: 48px;
                height: 48px;
                border-radius: 16px;
                margin: 0 auto .85rem;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #FFFFFF;
                font-size: 1.25rem;
                font-weight: 700;
                background: linear-gradient(140deg, #7DB9F7, #1648F5);
                box-shadow: 0 8px 20px rgba(40,95,220,.2);
            }

            .journey-step:nth-child(even) .journey-icon {
                background: linear-gradient(140deg, #B7D7FF, #3979F8);
            }

            /* NODE CARD */

            .journey-card {
                background: rgba(255,255,255,.92);
                border: 1px solid #DFEAF7;
                border-radius: 16px;
                padding: .95rem .8rem;
                box-shadow: 0 7px 18px rgba(46,91,144,.045);
                min-height: 155px;
            }

            .journey-number {
                color: #78AEE8;
                font-size: .7rem;
                font-weight: 800;
                letter-spacing: .1em;
                margin-bottom: .4rem;
            }

            .journey-card h3 {
                color: #214D7B !important;
                font-size: .88rem;
                line-height: 1.4;
                margin: 0 0 .45rem;
            }

            .journey-card p {
                color: #748BA3;
                font-size: .76rem;
                line-height: 1.55;
                margin: 0;
            }

            .journey-step:last-child .journey-card {
                background: linear-gradient(145deg, #EAF3FF, #DDEEFF);
                border-color: #C9E0F8;
            }

            /* ================= JOURNEY CONNECTOR ================= */

            .journey-connector {
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 220px;
                z-index: 1;
                pointer-events: none;
            }

            /* ================= JOURNEY NOTE ================= */

            .journey-note {
                border-left: 3px solid #72AEEB;
                background: #F2F8FF;
                border-radius: 0 14px 14px 0;
                color: #63809E;
                padding: 1rem 1.2rem;
                margin-top: 1.3rem;
                font-size: .87rem;
                line-height: 1.7;
            }

            /* ================= RESPONSIVE ================= */

            @media(max-width: 1100px) {

                .journey-grid {
                    grid-template-columns: repeat(3, minmax(0, 1fr));
                }

                .journey-step:nth-child(n) {
                    padding: 0;
                }

                .journey-connector {
                    display: none;
                }

                .journey-card {
                    min-height: 170px;
                }
            }

            @media(max-width: 700px) {

                .overview-hero {
                    padding: 2rem 1.4rem;
                }

                .journey-grid {
                    grid-template-columns: repeat(2, minmax(0, 1fr));
                }

                .journey-card {
                    min-height: 155px;
                }
            }

            @media(max-width: 480px) {

                .journey-grid {
                    grid-template-columns: 1fr;
                }

                .journey-icon {
                    margin-left: 0;
                }

                .journey-card {
                    min-height: unset;
                }
            }

            </style>
            """
        ),
        unsafe_allow_html=True,
    )


# =========================================================
# 2. REUSABLE COMPONENTS
# =========================================================

def _section(kicker, title, description=""):
    st.markdown(
        textwrap.dedent(
            f"""
            <div class="overview-section">
                <div class="section-kicker">{kicker}</div>
                <h2 class="section-title">{title}</h2>
                <div class="section-description">{description}</div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )


def _background_card(title, description):
    st.markdown(
        textwrap.dedent(
            f"""
            <div class="background-card">
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )


def _objective_card(number, title, description):
    st.markdown(
        textwrap.dedent(
            f"""
            <div class="objective-card">
                <div class="objective-number">{number}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )


def _journey_step(number, icon, title, description):
    return textwrap.dedent(
        f"""
        <div class="journey-step">
            <div class="journey-icon">{icon}</div>
            <div class="journey-card">
                <div class="journey-number">STEP {number}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
        </div>
        """
    )


# =========================================================
# 3. MAIN PAGE
# =========================================================

def render():

    _inject_styles()

    # -----------------------------------------------------
    # HERO
    # -----------------------------------------------------

    st.markdown(
        textwrap.dedent(
            """
            <div class="overview-hero">
                <div class="hero-label">
                    Pengantar Sains Data · Data Exploration
                </div>

                <h1>Laptop Analytics Dashboard</h1>

                <div class="hero-lead">
                    Memahami pasar laptop melalui data, spesifikasi, dan harga.
                </div>

                <div class="hero-copy">
                    Mengeksplorasi beragam karakteristik laptop untuk melihat
                    bagaimana spesifikasi, teknologi, dan harga membentuk
                    perbedaan antarperangkat serta pola di pasar.
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    # -----------------------------------------------------
    # BACKGROUND
    # -----------------------------------------------------

    _section(
        "01 · Latar Belakang",
        "Memilih laptop bukan sekadar membandingkan harga.",
        (
            "Setiap laptop memiliki kombinasi spesifikasi, fitur, dan "
            "karakteristik yang berbeda. Perbedaan tersebut membuat laptop "
            "tidak selalu dapat dibandingkan hanya melalui satu aspek."
        ),
    )

    background_cols = st.columns(2, gap="medium")

    with background_cols[0]:
        _background_card(
            "Kompleksitas Spesifikasi",
            (
                "Prosesor, GPU, memori, penyimpanan, layar, dan fitur lainnya "
                "membentuk karakteristik perangkat yang beragam."
            ),
        )

    with background_cols[1]:
        _background_card(
            "Perbedaan Harga dan Kemampuan",
            (
                "Harga menjadi salah satu pertimbangan dalam memilih laptop, "
                "tetapi perlu dipahami bersama karakteristik dan kemampuan "
                "spesifikasi yang ditawarkan."
            ),
        )

    # -----------------------------------------------------
    # OBJECTIVES
    # -----------------------------------------------------

    _section(
        "02 · Tujuan Proyek",
        "Mengubah data menjadi pemahaman yang lebih bermakna.",
        (
            "Analisis dilakukan untuk mengeksplorasi pasar, memahami "
            "hubungan antarvariabel, dan menemukan pola karakteristik "
            "laptop berdasarkan data."
        ),
    )

    objectives = [
        (
            "01",
            "Eksplorasi Pasar",
            (
                "Memahami distribusi harga, karakteristik laptop, "
                "serta variasi produk."
            ),
        ),
        (
            "02",
            "Analisis Hubungan",
            (
                "Mengeksplorasi hubungan antara harga, spesifikasi, "
                "dan karakteristik lainnya."
            ),
        ),
        (
            "03",
            "Identifikasi Pola",
            (
                "Menemukan pola dan kesamaan karakteristik "
                "antarperangkat."
            ),
        ),
        (
            "04",
            "Segmentasi Laptop",
            (
                "Mengelompokkan laptop berdasarkan kemiripan "
                "karakteristik spesifikasinya."
            ),
        ),
    ]

    objective_cols = st.columns(2, gap="medium")

    for i, (number, title, description) in enumerate(objectives):

        with objective_cols[i % 2]:
            _objective_card(
                number,
                title,
                description,
            )

    # -----------------------------------------------------
    # ANALYTICAL JOURNEY
    # -----------------------------------------------------

    _section(
        "03 · Analytical Journey",
        "Perjalanan analisis data",
        (
            "Mulai dari memahami data, mengeksplorasi pola, hingga menyusun "
            "kesimpulan dan rekomendasi berdasarkan hasil analisis."
        ),
    )

    journey = [
        (
            "01",
            "▤",
            "Data Overview",
            "Memahami struktur, karakteristik, dan kualitas dataset.",
        ),
        (
            "02",
            "⌁",
            "Exploratory Data Analysis",
            (
                "Mengeksplorasi distribusi, karakteristik pasar, "
                "dan pola antarvariabel."
            ),
        ),
        (
            "03",
            "◈",
            "Data Preprocessing",
            (
                "Menyiapkan data agar sesuai dengan kebutuhan "
                "analisis dan pemodelan."
            ),
        ),
        (
            "04",
            "✳",
            "Modeling",
            "Mengidentifikasi pola dan kelompok laptop melalui pemodelan.",
        ),
        (
            "05",
            "✦",
            "Key Insights",
            "Merangkum temuan utama yang diperoleh dari proses analisis.",
        ),
        (
            "06",
            "↗",
            "Conclusion & Recommendations",
            "Menyusun kesimpulan dan rekomendasi berdasarkan temuan.",
        ),
    ]

    # Build all journey nodes
    journey_nodes = "".join(
        _journey_step(number, icon, title, description)
        for number, icon, title, description in journey
    )

    # Render journey
    st.html(
    f"""
    <div class="journey-panel">
        <div class="journey-subtitle">
            From raw data to meaningful insights
        </div>

        <div class="journey-grid">
            {journey_nodes}
        </div>
    </div>

    <div class="journey-note">
        Setiap tahapan saling terhubung. Interpretasi dan rekomendasi
        disusun berdasarkan hasil analisis aktual, bukan asumsi awal.
    </div>
    """
)
