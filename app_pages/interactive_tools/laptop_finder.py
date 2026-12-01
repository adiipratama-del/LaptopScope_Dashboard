
import pandas as pd
import streamlit as st

from src.components.layout import page_header
from src.data.loader import load_laptop_data
from src.data.preprocessing import prepare_laptop_data
from src.analysis.scoring import calculate_laptop_scores


def format_price(value):
    """Mengatur format harga dalam Rupiah."""
    return f"Rp {value:,.0f}".replace(",", ".")


def render() -> None:
    page_header(
        "Laptop Finder",
        "Temukan laptop yang sesuai dengan anggaran dan kebutuhan spesifikasi."
    )

    # 1. Memuat dan mempersiapkan dataset
    try:
        df = prepare_laptop_data(load_laptop_data())

        if df.empty:
            st.warning("Dataset laptop tidak tersedia.")
            return

        # Menghitung skor seluruh laptop sebelum filtering
        df = calculate_laptop_scores(df)

    except FileNotFoundError:
        st.error("Dataset laptop tidak ditemukan.")
        return

    # 2. Filter anggaran
    st.subheader("Atur Kebutuhan Laptop")

    budget = st.number_input(
        "Anggaran maksimum (Rp)",
        min_value=int(df["price"].min()),
        max_value=int(df["price"].max()),
        value=None,
        placeholder="Masukkan anggaran maksimum...",
        step=1000000
    )

    # 3. Filter spesifikasi minimum
    st.markdown("**Spesifikasi Minimum**")

    col1, col2, col3 = st.columns(3)

    with col1:
        min_ram = st.selectbox(
            "RAM minimum (GB)",
            options=[None, 4, 8, 16, 32, 64, 128],
            format_func=lambda x: (
                "Pilih RAM minimum" if x is None else str(x)
            ),
            index=0
        )

    with col2:
        min_storage = st.selectbox(
            "Storage minimum (GB)",
            options=[None, 128, 256, 512, 1024, 2048, 4096],
            format_func=lambda x: (
                "Pilih Storage minimum" if x is None else str(x)
            ),
            index=0
        )

    with col3:
        min_cpu = st.number_input(
            "CPU PassMark minimum",
            min_value=0,
            value=None,
            placeholder="Masukkan CPU minimum...",
            step=1000
        )

    # 4. Filter data laptop
    filtered_df = df.copy()

    if budget is not None:
        filtered_df = filtered_df[
            filtered_df["price"] <= budget
        ]

    if min_ram is not None:
        filtered_df = filtered_df[
            filtered_df["ram_gb"] >= min_ram
        ]

    if min_storage is not None:
        filtered_df = filtered_df[
            filtered_df["penyimpanan_internal_gb"] >= min_storage
        ]

    if min_cpu is not None and min_cpu > 0:
        filtered_df = filtered_df[
            filtered_df["hasil_passmark"] >= min_cpu
        ]

    # 5. Mengurutkan hasil berdasarkan Relative Value Score
    filtered_df = filtered_df.sort_values(
        by="relative_value_score",
        ascending=False
    )

    # 6. Menampilkan hasil pencarian
    st.divider()
    st.subheader("Hasil Pencarian")

    st.metric(
        "Laptop yang Memenuhi Kriteria",
        f"{len(filtered_df)} laptop"
    )

    if filtered_df.empty:
        st.warning(
            "Tidak ditemukan laptop yang memenuhi kriteria. "
            "Coba naikkan anggaran atau turunkan spesifikasi minimum."
        )
        return

    # 7. Menampilkan tabel hasil pencarian
    display_df = filtered_df[
        [
            "nama_laptop",
            "price",
            "hasil_passmark",
            "ram_gb",
            "penyimpanan_internal_gb",
            "specification_score",
            "relative_value_score"
        ]
    ].copy()

    display_df = display_df.rename(
        columns={
            "nama_laptop": "Nama Laptop",
            "price": "Harga (Rp)",
            "hasil_passmark": "CPU PassMark",
            "ram_gb": "RAM (GB)",
            "penyimpanan_internal_gb": "Storage (GB)",
            "specification_score": "Specification Score",
            "relative_value_score": "Relative Value Score"
        }
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    # 8. Menampilkan rekomendasi laptop terbaik
    st.subheader("Rekomendasi Teratas")

    top_laptop = filtered_df.iloc[0]

    st.success(
        f"Laptop dengan Relative Value Score tertinggi: "
        f"**{top_laptop['nama_laptop']}**"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Harga",
            format_price(top_laptop["price"])
        )

    with col2:
        st.metric(
            "Specification Score",
            f"{top_laptop['specification_score']:.2f}"
        )

    with col3:
        st.metric(
            "Relative Value Score",
            f"{top_laptop['relative_value_score']:.2f}"
        )

    st.caption(
        "Rekomendasi diurutkan berdasarkan Relative Value Score "
        "tertinggi dari seluruh laptop yang memenuhi kriteria."
    )
