import streamlit as st
from src.components.layout import page_header


def _section_label(text: str) -> None:
    st.markdown(
        f'<div class="overview-label">{text}</div>',
        unsafe_allow_html=True,
    )


def _inject_overview_styles() -> None:
    st.markdown(
        """
        <style>
        .overview-hero {
            background: linear-gradient(120deg, #702C36 0%, #4B2029 75%, #17365D 100%);
            padding: 2.4rem 2.2rem;
            border-radius: 20px;
            color: #fff;
            margin: 0.4rem 0 1.4rem 0;
        }
        .overview-hero-eyebrow {
            color: #E8C8CE;
            letter-spacing: 0.12em;
            font-size: 0.76rem;
            font-weight: 700;
            text-transform: uppercase;
            margin-bottom: 0.8rem;
        }
        .overview-hero h1 {
            color: #fff !important;
            font-size: clamp(2rem, 4vw, 3.2rem);
            line-height: 1.08;
            margin: 0 0 0.7rem 0;
        }
        .overview-hero h3 {
            color: #F1DDE0 !important;
            font-weight: 500;
            margin: 0 0 1rem 0;
        }
        .overview-hero p {
            color: #fff;
            font-size: 1rem;
            max-width: 760px;
            margin: 0;
            line-height: 1.65;
        }
        .overview-label {
            color: #8B3444;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            font-size: 0.74rem;
            font-weight: 750;
            margin: 1.2rem 0 0.35rem 0;
        }
        .overview-card {
            border: 1px solid rgba(112, 44, 54, 0.14);
            border-radius: 14px;
            padding: 1rem 1.05rem;
            height: 100%;
            background: #F4EBDD;
        }
        .overview-card h4 {
            color: #702C36;
            font-size: 1.03rem;
            margin: 0 0 0.45rem 0;
        }
        .overview-card p {
            color: #51483F;
            line-height: 1.55;
            font-size: 0.91rem;
            margin: 0;
        }
        .overview-card.navy h4 {
            color: #17365D;
        }
        .overview-question {
            border-left: 3px solid #702C36;
            background: #F7F8FA;
            border-radius: 0 10px 10px 0;
            padding: 0.85rem 1rem;
            margin: 0.45rem 0;
        }
        .overview-question strong {
            display: block;
            color: #17365D;
            font-size: 0.84rem;
            margin-bottom: 0.2rem;
        }
        .overview-question p {
            color: #343B46;
            line-height: 1.5;
            margin: 0;
        }
        .overview-kpi {
            background: #F4EBDD;
            border-radius: 14px;
            padding: 1rem 1.1rem;
            min-height: 105px;
        }
        .overview-kpi .value {
            color: #702C36;
            font-size: 1.8rem;
            line-height: 1.15;
            font-weight: 800;
        }
        .overview-kpi .label {
            color: #51483F;
            font-size: 0.82rem;
            font-weight: 600;
            margin-top: 0.35rem;
        }
        .overview-kpi .note {
            color: #7B7067;
            font-size: 0.72rem;
            margin-top: 0.3rem;
        }
        .overview-journey {
            background: #F4EBDD;
            border-radius: 12px;
            padding: 0.95rem 1rem;
            margin: 0.35rem 0;
        }
        .overview-journey .step {
            color: #702C36;
            font-weight: 800;
            font-size: 0.78rem;
            letter-spacing: 0.06em;
        }
        .overview-journey h4 {
            color: #17365D;
            margin: 0.2rem 0 0.25rem 0;
            font-size: 1rem;
        }
        .overview-journey p {
            color: #51483F;
            margin: 0;
            font-size: 0.87rem;
            line-height: 1.5;
        }
        .overview-tools {
            background: #172B46;
            border-radius: 16px;
            padding: 1.15rem;
            height: 100%;
        }
        .overview-tools h4 {
            color: #fff;
            margin: 0 0 0.45rem 0;
        }
        .overview-tools p {
            color: #DCE5F1;
            font-size: 0.88rem;
            line-height: 1.5;
            margin: 0;
        }
        .overview-closing {
            background: linear-gradient(120deg, #172B46, #28466A);
            border-radius: 16px;
            padding: 1.3rem 1.5rem;
            margin-top: 1rem;
        }
        .overview-closing h3 {
            color: #fff !important;
            margin: 0 0 0.4rem 0;
        }
        .overview-closing p {
            color: #DCE5F1;
            margin: 0;
            line-height: 1.6;
        }
        @media (max-width: 768px) {
            .overview-hero { padding: 1.6rem 1.25rem; }
            .overview-hero h1 { font-size: 2rem; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _card(title: str, description: str, navy: bool = False) -> None:
    variant = " navy" if navy else ""
    st.markdown(
        f"""
        <div class="overview-card{variant}">
            <h4>{title}</h4>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render() -> None:
    _inject_overview_styles()
    page_header(
        "Project Overview",
        "Exploring Laptop Specifications, Pricing, and Relative Value.",
    )

    st.markdown(
        """
        <section class="overview-hero">
            <div class="overview-hero-eyebrow">Data Exploration Project</div>
            <h1>Laptop Analytics Dashboard</h1>
            <h3>Exploring Laptop Specifications, Pricing, and Relative Value</h3>
            <p>Explore the laptop market through data — uncover patterns in specifications,
            pricing, brands, and technology to better understand how laptops differ
            from one another.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    _section_label("01 · Project Background")
    st.markdown("## Finding the right laptop is more than comparing prices.")
    st.markdown(
        """
        Laptop hadir dengan beragam konfigurasi spesifikasi, teknologi, dan rentang
        harga. Setiap perangkat menawarkan kombinasi kemampuan yang berbeda, sehingga
        membandingkan laptop tidak selalu sederhana hanya dengan melihat satu
        spesifikasi atau harga jualnya.

        Perbedaan prosesor, graphics processing unit (GPU), kapasitas memori,
        penyimpanan, display, hingga fitur teknologi membuat karakteristik setiap
        laptop menjadi multidimensional.

        Melalui pendekatan data analytics, berbagai karakteristik tersebut dapat
        dieksplorasi secara sistematis untuk memahami pola pasar, hubungan antara
        spesifikasi dan harga, serta kesamaan karakteristik antarperangkat.
        """
    )

    background_cols = st.columns(2, gap="medium")
    with background_cols[0]:
        _card("Specifications", "Beragam kombinasi komponen dan fitur membentuk karakteristik setiap laptop.")
    with background_cols[1]:
        _card("Pricing", "Harga berbeda antarperangkat, tetapi perbedaan harga belum menjelaskan seluruh kemampuan laptop.", navy=True)
    background_cols = st.columns(2, gap="medium")
    with background_cols[0]:
        _card("Market Diversity", "Brand dan segmentasi produk menghadirkan beragam karakteristik dalam pasar laptop.", navy=True)
    with background_cols[1]:
        _card("Data Perspective", "Analisis multivariabel membantu melihat pola yang tidak terlihat melalui perbandingan sederhana.")

    _section_label("02 · Project Objectives")
    st.markdown("## Turning laptop data into meaningful insights.")
    objective_cols = st.columns(2, gap="medium")
    objectives = [
        ("Explore the Market", "Memahami karakteristik pasar laptop melalui distribusi harga, brand, dan spesifikasi umum."),
        ("Analyze Relationships", "Mengeksplorasi hubungan antara harga dan spesifikasi, serta pola antarvariabel laptop."),
        ("Discover Segments", "Mengidentifikasi kelompok laptop berdasarkan kesamaan karakteristik spesifikasi."),
        ("Evaluate Relative Value", "Mengeksplorasi perbandingan kemampuan spesifikasi laptop dengan posisi harga relatifnya."),
    ]
    for i, (title, desc) in enumerate(objectives):
        with objective_cols[i % 2]:
            _card(title, desc, navy=(i % 2 == 1))

    _section_label("03 · Research Questions")
    st.markdown("## Questions driving the analysis")
    questions = [
        ("Market & Pricing", "How is the laptop market structured in terms of price and product characteristics?"),
        ("Specifications & Pricing", "How are laptop specifications associated with their prices?"),
        ("Specification Patterns", "What patterns and relationships can be identified among laptop specifications?"),
        ("Brand & Technology", "How do laptop brands differ in their specifications and technological characteristics?"),
        ("Laptop Segmentation", "Can laptops be grouped according to similarities in their specifications?"),
        ("Relative Value", "How does the specification profile of a laptop compare with its relative price position?"),
    ]
    for category, question in questions:
        st.markdown(
            f"""
            <div class="overview-question">
                <strong>{category}</strong>
                <p>{question}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    _section_label("04 · Dataset at a Glance")
    st.markdown("## Exploring laptop specifications and market data")
    st.markdown(
        "Dataset awal proyek berasal dari Versus dan memuat informasi harga serta "
        "karakteristik spesifikasi berbagai laptop."
    )
    kpi_cols = st.columns(3, gap="medium")
    kpis = [
        ("1,249", "Laptop Records", "Dataset awal"),
        ("105", "Variables", "Dataset awal"),
        ("Versus", "Data Source", "Sumber dataset"),
    ]
    for col, (value, label, note) in zip(kpi_cols, kpis):
        with col:
            st.markdown(
                f"""
                <div class="overview-kpi">
                    <div class="value">{value}</div>
                    <div class="label">{label}</div>
                    <div class="note">{note}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    st.caption("Angka dataset merupakan informasi awal dan akan diverifikasi kembali terhadap data yang digunakan pada pipeline final.")

    data_categories = [
        ("Processor & Graphics", "CPU, GPU, dan karakteristik komputasi"),
        ("Memory & Storage", "RAM, kapasitas penyimpanan, dan konfigurasi memori"),
        ("Display", "Karakteristik layar dan spesifikasi visual"),
        ("Physical Characteristics", "Dimensi, berat, dan karakteristik fisik"),
        ("Connectivity & Ports", "Konektivitas dan jenis port yang tersedia"),
        ("Technology & Features", "Fitur teknologi dan karakteristik tambahan perangkat"),
    ]
    data_cols = st.columns(2, gap="medium")
    for i, (title, description) in enumerate(data_categories):
        with data_cols[i % 2]:
            _card(title, description, navy=(i % 2 == 1))

    st.info(
        "Data tidak langsung digunakan begitu saja. Setiap variabel akan ditinjau "
        "berdasarkan tipe, kelengkapan, definisi, serta kesesuaiannya dengan kebutuhan "
        "analisis sebelum digunakan lebih lanjut."
    )

    _section_label("05 · Analytical Journey")
    st.markdown("## A structured journey through laptop analytics")
    st.markdown(
        "Ikuti tahapan analisis untuk memahami data, mengeksplorasi pola, "
        "menghasilkan insights, dan menyusun rekomendasi berdasarkan hasil."
    )
    journey = [
        ("01", "Data Overview", "Understand the dataset, its structure, and data quality."),
        ("02", "Exploratory Data Analysis", "Explore market characteristics, price distributions, and specification patterns."),
        ("03", "Data Preprocessing", "Prepare and transform data for analytical and modeling purposes."),
        ("04", "Modeling", "Apply analytical methods to investigate specification patterns and groupings."),
        ("05", "Key Insights", "Summarize the most meaningful findings from the analysis."),
        ("06", "Conclusion & Recommendations", "Connect findings with practical interpretations and recommendations."),
    ]
    for number, title, description in journey:
        st.markdown(
            f"""
            <div class="overview-journey">
                <div class="step">STEP {number}</div>
                <h4>{title}</h4>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    _section_label("06 · Interactive Tools")
    st.markdown("## Go beyond the analysis")
    st.markdown(
        "Explore laptop characteristics interactively and approach the data from your own perspective."
    )
    tool_cols = st.columns(3, gap="medium")
    tools = [
        ("Laptop Comparison", "Compare laptop specifications, prices, and characteristics side by side."),
        ("Laptop Finder", "Explore laptops based on specification preferences and relative value."),
        ("Cluster Explorer", "Explore laptop groups produced by clustering and understand each cluster's characteristics."),
    ]
    for col, (title, description) in zip(tool_cols, tools):
        with col:
            st.markdown(
                f"""
                <div class="overview-tools">
                    <h4>{title}</h4>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        """
        <div class="overview-closing">
            <h3>From data to exploration.</h3>
            <p>A diverse laptop market creates a multidimensional comparison problem.
            Through data exploration and analytical methods, we investigate how
            specifications, prices, brands, and technologies relate to one another —
            uncovering patterns, identifying groups, and transforming data into a
            more meaningful laptop exploration experience.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
