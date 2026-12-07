from pathlib import Path

import pandas as pd
import streamlit as st

from src.data.preprocessing import prepare_laptop_data


# Menentukan direktori utama project
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Menentukan lokasi dataset Excel
DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "Harga_Laptop_dan_Spesifikasi_Versus.xlsx"
)


@st.cache_data
def load_laptop_data(path: str = str(DATA_PATH)) -> pd.DataFrame:
    """
    Memuat dataset laptop mentah dari file Excel.

    Dataset mentah digunakan sebagai sumber utama
    dan tidak dimodifikasi secara langsung.
    """

    file_path = Path(path)

    # Memeriksa keberadaan file
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan: {file_path}. "
            "Pastikan file Excel tersedia di folder data/raw/."
        )

    # Membaca file Excel
    df = pd.read_excel(file_path, engine="openpyxl")

    return df


@st.cache_data
def get_laptop_data() -> pd.DataFrame | None:
    """
    Mengembalikan dataset laptop yang telah melalui preprocessing.

    Fungsi ini merupakan interface utama untuk halaman analisis.
    Mengembalikan None jika dataset belum tersedia.
    """

    try:
        raw_df = load_laptop_data()
        return prepare_laptop_data(raw_df)
    except FileNotFoundError:
        return None
