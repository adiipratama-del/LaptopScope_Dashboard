
import re

import pandas as pd
import streamlit as st

from src.components.layout import page_header
from src.data.loader import load_laptop_data
from src.data.preprocessing import prepare_laptop_data
from src.analysis.scoring import calculate_laptop_scores

def format_price(value):
    """Mengatur format harga dalam Rupiah."""
    if pd.isna(value):
        return "-"

    return f"Rp {value:,.0f}".replace(",", ".")

def format_laptop_name(name):
    """
    Membersihkan nama laptop untuk tampilan aplikasi.
    Mempertahankan merek, seri, model, dan ukuran layar.
    Dataset asli tidak diubah.
    """
    if pd.isna(name):
        return "-"

    clean_name = str(name).strip()

    specification_pattern = (
        r"\s+(?="
        # Processor
        r"Intel\s+(?:Core|Xeon|Celeron|Pentium)|"
        r"AMD\s+(?:Ryzen|Athlon)|"
        r"Qualcomm\s+Snapdragon|"
        r"Apple\s+M\d+\b|"

        # GPU
        r"Nvidia\s+GeForce|"
        r"NVIDIA\s+GeForce|"
        r"GeForce\s+(?:RTX|GTX)|"
        r"Radeon\s+(?:RX|Graphics)|"

        # RAM dan storage
        r"\d+\s*GB\s+RAM|"
        r"\d+\s*(?:GB|TB)\s*(?:SSD|HDD)|"

        # Fitur tambahan
        r"Touch Bar\s*&\s*Touch ID|"

        # Resolusi layar
        r"WQHD|WUXGA|FHD|UHD|QHD"
        r")"
    )

    clean_name = re.split(
        specification_pattern,
        clean_name,
        maxsplit=1,
        flags=re.IGNORECASE
    )[0]

    clean_name = re.sub(
        r"\s+(?:WQHD|WUXGA(?:\s+Plus)?|"
        r"FHD|UHD|QHD(?:\s+Plus)?)"
        r"(?:\s+IPS)?$",
        "",
        clean_name,
        flags=re.IGNORECASE
    )

    return clean_name.strip().rstrip("/").strip()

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

        # Menghitung skor seluruh laptop sebelum filtering.
        df = calculate_laptop_scores(df)

        # Nama khusus untuk tampilan.
        df["nama_tampilan"] = df["nama_laptop"].apply(
            format_laptop_name
        )

    except FileNotFoundError:
        st.error("Dataset laptop tidak ditemukan.")
        return

    except KeyError as error:
        st.error(
            f"Kolom yang dibutuhkan tidak ditemukan: {error}"
        )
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

    col1, col2 = st.columns(2)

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

    # 5. Mengurutkan hasil berdasarkan Relative Value Score
    filtered_df = filtered_df.sort_values(
        by="relative_value_score",
        ascending=False,
        na_position="last"
    )

    # Hanya laptop dengan skor lengkap yang masuk ranking.
    ranked_df = filtered_df[
        filtered_df["relative_value_score"].notna()
    ].copy()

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

    # 7. Menyiapkan tabel hasil pencarian
    display_columns = [
        "nama_tampilan",
        "price",
        "kecepatan_cpu_ghz",
        "thread_cpu_jumlah",
        "ram_gb",
        "penyimpanan_internal_gb",
        "ukuran_layar_inch",
        "resolusi",
        "jenis_layar",
        "berat_g",
        "specification_score",
        "relative_value_score"
    ]

    display_df = filtered_df[display_columns].copy()

    display_df = display_df.rename(
        columns={
            "nama_tampilan": "Nama Laptop",
            "price": "Harga (Rp)",
            "kecepatan_cpu_ghz": "Kecepatan CPU (GHz)",
            "thread_cpu_jumlah": "Thread CPU",
            "ram_gb": "RAM (GB)",
            "penyimpanan_internal_gb": "Storage (GB)",
            "ukuran_layar_inch": "Ukuran Layar (Inch)",
            "resolusi": "Resolusi",
            "jenis_layar": "Jenis Layar",
            "berat_g": "Berat (gram)",
            "specification_score": "Specification Score",
            "relative_value_score": "Relative Value Score"
        }
    )

    display_df["Harga (Rp)"] = display_df["Harga (Rp)"].apply(
        format_price
    )

    for column in [
        "Specification Score",
        "Relative Value Score"
    ]:
        display_df[column] = display_df[column].apply(
            lambda value: (
                "-"
                if pd.isna(value)
                else f"{value:.2f}"
            )
        )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    # 8. Menampilkan rekomendasi laptop terbaik
    st.subheader("Rekomendasi Teratas")

    if ranked_df.empty:
        st.warning(
            "Laptop ditemukan, tetapi belum ada laptop dengan "
            "skor lengkap untuk menentukan rekomendasi. "
            "Laptop dengan skor tidak lengkap tetap ditampilkan "
            "pada tabel hasil pencarian."
        )
        return

    top_laptop = ranked_df.iloc[0]

    st.success(
        f"Laptop dengan Relative Value Score tertinggi: "
        f"**{top_laptop['nama_tampilan']}**"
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
        "tertinggi dari laptop yang memiliki skor lengkap. "
        "Laptop dengan skor tidak lengkap tetap ditampilkan "
        "dalam tabel, tetapi tidak masuk pemeringkatan rekomendasi."
    )