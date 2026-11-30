from pathlib import Path
import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "laptops.csv"

@st.cache_data
def load_laptop_data(path: str = str(DATA_PATH)) -> pd.DataFrame:
    """Read the shared processed dataset. Update path/encoding after data agreement."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan: {file_path}. "
            "Letakkan CSV final di data/processed/laptops.csv."
        )
    return pd.read_csv(file_path)

def get_laptop_data() -> pd.DataFrame | None:
    """Return the shared dataset, or None while the dataset is not yet supplied."""
    try:
        return load_laptop_data()
    except FileNotFoundError:
        return None
