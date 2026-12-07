
import streamlit as st
import pandas as pd
import plotly.express as px

from src.data.loader import get_laptop_data


def render() -> None:
    st.subheader("Brand & Technology Trends")
    st.caption(
        "Explore laptop brand distribution and compare "
        "hardware specifications across brands."
    )

    df = get_laptop_data()
    if df is None:
        st.error("Dataset tidak ditemukan. Pastikan file tersedia di folder data/raw/.")
        return

    # Menyiapkan kolom numerik
    numeric_cols = [
        "ram_gb",
        "penyimpanan_internal_gb",
        "hasil_passmark",
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    analysis_df = df.dropna(subset=["brand"]).copy()

    st.markdown("### Brand Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Brands", analysis_df["brand"].nunique())

    with col2:
        st.metric("Total Laptops", f"{len(analysis_df):,}")

    with col3:
        most_common = analysis_df["brand"].value_counts().idxmax()
        st.metric("Most Represented Brand", most_common)

    st.divider()

    st.markdown("### Brand & Technology Analysis")

    # 1. Brand Distribution
    brand_counts = (
        analysis_df["brand"]
        .value_counts()
        .reset_index()
    )
    brand_counts.columns = ["Brand", "Number of Laptops"]

    fig_brand = px.bar(
        brand_counts,
        x="Brand",
        y="Number of Laptops",
        title="Laptop Distribution by Brand",
        color="Number of Laptops",
        color_continuous_scale="Blues",
    )
    fig_brand.update_layout(xaxis_tickangle=-45)

    # 2. RAM Capacity by Brand
    ram_data = analysis_df.dropna(subset=["ram_gb"])

    ram_brand = (
        ram_data.groupby("brand")["ram_gb"]
        .median()
        .reset_index()
        .sort_values("ram_gb", ascending=False)
    )

    fig_ram = px.bar(
        ram_brand,
        x="brand",
        y="ram_gb",
        title="Median RAM Capacity by Brand",
        labels={
            "brand": "Brand",
            "ram_gb": "Median RAM (GB)",
        },
        color="ram_gb",
        color_continuous_scale="Teal",
    )
    fig_ram.update_layout(xaxis_tickangle=-45)

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(fig_brand, use_container_width=True)

    with col2:
        st.plotly_chart(fig_ram, use_container_width=True)

    # 3. Storage Capacity by Brand
    storage_data = analysis_df.dropna(
        subset=["penyimpanan_internal_gb"]
    )

    storage_brand = (
        storage_data.groupby("brand")["penyimpanan_internal_gb"]
        .median()
        .reset_index()
        .sort_values(
            "penyimpanan_internal_gb",
            ascending=False,
        )
    )

    fig_storage = px.bar(
        storage_brand,
        x="brand",
        y="penyimpanan_internal_gb",
        title="Median Storage Capacity by Brand",
        labels={
            "brand": "Brand",
            "penyimpanan_internal_gb": "Median Storage (GB)",
        },
        color="penyimpanan_internal_gb",
        color_continuous_scale="Purples",
    )
    fig_storage.update_layout(xaxis_tickangle=-45)

    # 4. CPU Performance by Brand
    cpu_data = analysis_df.dropna(subset=["hasil_passmark"])

    cpu_brand = (
        cpu_data.groupby("brand")["hasil_passmark"]
        .median()
        .reset_index()
        .sort_values("hasil_passmark", ascending=False)
    )

    fig_cpu = px.bar(
        cpu_brand,
        x="brand",
        y="hasil_passmark",
        title="Median CPU Performance by Brand",
        labels={
            "brand": "Brand",
            "hasil_passmark": "Median Multi-thread CPU Score",
        },
        color="hasil_passmark",
        color_continuous_scale="Oranges",
    )
    fig_cpu.update_layout(xaxis_tickangle=-45)

    col3, col4 = st.columns(2)

    with col3:
        st.plotly_chart(fig_storage, use_container_width=True)

    with col4:
        st.plotly_chart(fig_cpu, use_container_width=True)
