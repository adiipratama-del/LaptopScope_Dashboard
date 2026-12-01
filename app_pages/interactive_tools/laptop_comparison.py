
import pandas as pd
import streamlit as st

from src.components.layout import page_header
from src.data.loader import load_laptop_data
from src.data.preprocessing import prepare_laptop_data
from src.analysis.scoring import calculate_laptop_scores


def format_number(value):
    """Mengatur format angka."""
    if pd.isna(value):
        return "-"

    return f"{value:,.2f}"


def format_price(value):
    """Mengatur format harga dalam Rupiah."""
    if pd.isna(value):
        return "-"

    return f"Rp {value:,.0f}".replace(",", ".")


def render() -> None:
    page_header(
        "Laptop Comparison",
        "Bandingkan spesifikasi, harga, dan nilai relatif beberapa laptop."
    )

    # 1. Load dan preprocessing seluruh dataset
    try:
        df = prepare_laptop_data(load_laptop_data())

        if df.empty:
            st.warning("Dataset laptop tidak tersedia.")
            return

        # 2. Hitung skor seluruh laptop sebelum pemilihan
        df = calculate_laptop_scores(df)

    except FileNotFoundError:
        st.error("Dataset laptop tidak ditemukan.")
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
            f"{df.loc[idx, 'nama_laptop']} (Data #{idx + 1})"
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
            f"{row['nama_laptop']} (Data #{idx + 1})"
        )

        comparison_data[laptop_name] = {
            "Harga": format_price(row["price"]),
            "CPU PassMark (Multi-thread)": format_number(
                row["hasil_passmark"]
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
        "Specification Score dan Relative Value Score "
        "dihitung berdasarkan persentil seluruh dataset."
    )

    # 7. Tampilkan ringkasan skor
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
