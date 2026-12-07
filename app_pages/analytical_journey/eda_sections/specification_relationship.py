
import streamlit as st
import pandas as pd
import plotly.express as px

from src.data.loader import get_laptop_data


def render() -> None:
    st.subheader("Specification Relationship")
    st.caption(
        "Analisis hubungan antara kapasitas memori, penyimpanan, "
        "dan performa prosesor laptop."
    )

    # Mengambil data yang telah melalui preprocessing
    df = get_laptop_data()
    if df is None:
        st.error("Dataset tidak ditemukan. Pastikan file tersedia di folder data/raw/.")
        return

    # Memastikan variabel yang digunakan berbentuk numerik
    numeric_cols = [
        "ram_gb",
        "penyimpanan_internal_gb",
        "thread_cpu_jumlah",
        "hasil_passmark_tunggal",
        "hasil_passmark",
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Menghapus missing value hanya untuk variabel analisis
    analysis_df = df[numeric_cols].dropna()

    if analysis_df.empty:
        st.warning("Tidak tersedia data yang cukup untuk analisis.")
        return

    # ==========================
    # KPI SUMMARY
    # ==========================

    st.markdown("### Specification Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Laptops",
            f"{len(df):,}"
        )

    with col2:
        st.metric(
            "Median RAM",
            f"{analysis_df['ram_gb'].median():.0f} GB"
        )

    with col3:
        st.metric(
            "Median Storage",
            f"{analysis_df['penyimpanan_internal_gb'].median():,.0f} GB"
        )

    with col4:
        st.metric(
            "Median CPU Score",
            f"{analysis_df['hasil_passmark'].median():,.0f}"
        )

    st.divider()

    # ==========================
    # VISUALIZATION
    # ==========================

    st.markdown("### Specification Relationship Analysis")

    col1, col2 = st.columns(2)

    with col1:
        fig_ram = px.scatter(
            analysis_df,
            x="ram_gb",
            y="hasil_passmark",
            title="RAM vs CPU Performance",
            labels={
                "ram_gb": "RAM Capacity (GB)",
                "hasil_passmark": "CPU Multi-thread Score",
            },
            opacity=0.6,
        )
        st.plotly_chart(fig_ram, use_container_width=True)

    with col2:
        fig_threads = px.scatter(
            analysis_df,
            x="thread_cpu_jumlah",
            y="hasil_passmark",
            title="CPU Threads vs Performance",
            labels={
                "thread_cpu_jumlah": "Number of CPU Threads",
                "hasil_passmark": "CPU Multi-thread Score",
            },
            opacity=0.6,
        )
        st.plotly_chart(fig_threads, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:
        fig_performance = px.scatter(
            analysis_df,
            x="hasil_passmark_tunggal",
            y="hasil_passmark",
            title="Single-thread vs Multi-thread Performance",
            labels={
                "hasil_passmark_tunggal": "Single-thread Score",
                "hasil_passmark": "Multi-thread Score",
            },
            opacity=0.6,
        )
        st.plotly_chart(fig_performance, use_container_width=True)

    with col4:
        correlation_cols = [
            "ram_gb",
            "penyimpanan_internal_gb",
            "thread_cpu_jumlah",
            "hasil_passmark_tunggal",
            "hasil_passmark",
        ]

        correlation = analysis_df[correlation_cols].corr()

        fig_corr = px.imshow(
            correlation,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Specification Correlation Heatmap",
            labels={"color": "Correlation"},
        )

        st.plotly_chart(fig_corr, use_container_width=True)
