
import re

import pandas as pd
import streamlit as st

from src.components.layout import page_header
from src.data.loader import load_laptop_data
from src.data.preprocessing import prepare_laptop_data
from src.analysis.scoring import (
    calculate_laptop_scores,
    clean_passmark
)


def format_number(value):
    """Mengatur format angka dengan aman untuk data numerik maupun teks."""
    if pd.isna(value):
        return "-"

    numeric_value = pd.to_numeric(value, errors="coerce")

    if pd.isna(numeric_value):
        return str(value)

    return f"{numeric_value:,.2f}"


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
        "Laptop Comparison",
        "Bandingkan spesifikasi, harga, dan nilai relatif beberapa laptop."
    )

    # 1. Load dan preprocessing dataset
    try:
        df = prepare_laptop_data(load_laptop_data())

        if df.empty:
            st.warning("Dataset laptop tidak tersedia.")
            return

        # 2. Hitung skor seluruh laptop
        df = calculate_laptop_scores(df)

        # Nama khusus untuk tampilan.
        df["nama_tampilan"] = df["nama_laptop"].apply(
            format_laptop_name
        )

        # PassMark anomali ditampilkan sebagai missing.
        df["passmark_display"] = clean_passmark(
            df["hasil_passmark"]
        )

    except FileNotFoundError:
        st.error("Dataset laptop tidak ditemukan.")
        return

    except KeyError as error:
        st.error(
            f"Kolom yang dibutuhkan tidak ditemukan: {error}"
        )
        return

    # 3. Pilihan laptop
    st.subheader("Pilih Laptop")

    st.caption(
        "Pilih minimal dua laptop untuk membandingkan harga "
        "dan spesifikasinya."
    )

    selected_indices = st.multiselect(
        "Laptop yang ingin dibandingkan",
        options=df.index.tolist(),
        format_func=lambda idx: (
            f"{df.loc[idx, 'nama_tampilan']} (Data #{idx + 1})"
        ),
        placeholder="Pilih minimal dua laptop..."
    )

    # 4. Validasi pilihan
    if len(selected_indices) < 2:
        st.info("Silakan pilih minimal dua laptop.")
        return

    # 5. Siapkan data perbandingan
    selected_df = df.loc[selected_indices]

    comparison_data = {}

    for idx, row in selected_df.iterrows():

        laptop_name = (
            f"{row['nama_tampilan']} (Data #{idx + 1})"
        )

        comparison_data[laptop_name] = {
            "Harga": format_price(row["price"]),

            "CPU PassMark (Multi-thread)": format_number(
                row["passmark_display"]
            ),

            "Kecepatan CPU (GHz)": format_number(
                row["kecepatan_cpu_ghz"]
            ),

            "Jumlah Thread CPU": format_number(
                row["thread_cpu_jumlah"]
            ),

            "GPU Proxy Score": format_number(
                row["gpu_percentile"]
            ),

            "GPU Turbo (MHz)": format_number(
                row["turbo_gpu_mhz"]
            ),

            "Shading Units": format_number(
                row["shading_unit"]
            ),

            "Texture Mapping Units (TMU)": format_number(
                row["texture_mapping_units_tmu"]
            ),

            "Render Output Units (ROP)": format_number(
                row["render_output_units_rop"]
            ),

            "RAM (GB)": format_number(row["ram_gb"]),

            "Storage (GB)": format_number(
                row["penyimpanan_internal_gb"]
            ),

            "Ukuran Layar (Inch)": format_number(
                row["ukuran_layar_inch"]
            ),

            "Resolusi Layar": (
                "-"
                if pd.isna(row["resolusi"])
                else str(row["resolusi"])
            ),

            "Jenis Layar": (
                "-"
                if pd.isna(row["jenis_layar"])
                else str(row["jenis_layar"])
            ),

            "Berat (gram)": format_number(row["berat_g"]),

            "Refresh Rate": format_number(
                row["tingkat_penyegaran"]
            ),

            "Specification Score": format_number(
                row["specification_score"]
            ),

            "Relative Value Score": format_number(
                row["relative_value_score"]
            )
        }

    # 6. Tampilkan tabel perbandingan
    st.subheader("Hasil Perbandingan")

    comparison_df = pd.DataFrame(comparison_data)

    st.dataframe(
        comparison_df,
        use_container_width=True
    )

    st.caption(
        "Specification Score dan Relative Value Score dihitung "
        "berdasarkan persentil seluruh dataset. Nilai PassMark "
        "yang ditandai sebagai anomali tidak digunakan dalam "
        "perhitungan CPU Score. GPU Proxy Score merupakan "
        "indikator proxy berdasarkan spesifikasi GPU yang tersedia."
    )

    # 7. Ringkasan skor
    st.subheader("Ringkasan Skor")

    score_columns = st.columns(len(selected_indices))

    for column, (laptop_name, laptop_data) in zip(
        score_columns,
        comparison_data.items()
    ):
        with column:
            st.markdown(f"**{laptop_name}**")

            st.metric(
                "Specification Score",
                laptop_data["Specification Score"]
            )

            st.metric(
                "Relative Value Score",
                laptop_data["Relative Value Score"]
            )
