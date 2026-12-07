
import pandas as pd


# Batas sementara untuk menandai anomali PassMark.
# Perlu dikonfirmasi kembali berdasarkan sumber data.
PASSMARK_MIN_VALID = 5000


def calculate_percentile(series: pd.Series) -> pd.Series:
    """
    Menghitung percentile rank setiap laptop.
    Missing value tetap menjadi NaN.
    """
    numeric_series = pd.to_numeric(series, errors="coerce")

    return numeric_series.rank(
        method="average",
        pct=True
    ) * 100


def clean_passmark(series: pd.Series) -> pd.Series:
    """
    Menandai nilai PassMark di bawah batas minimum
    sebagai missing value untuk keperluan scoring.

    Dataset asli tidak diubah.
    """
    passmark = pd.to_numeric(series, errors="coerce")

    passmark = passmark.where(
        passmark >= PASSMARK_MIN_VALID
    )

    return passmark


def calculate_gpu_score(df: pd.DataFrame) -> pd.Series:
    """
    Menghitung GPU Proxy Score dari empat indikator.
    Skor hanya tersedia jika seluruh indikator tersedia.
    """
    gpu_columns = [
        "turbo_gpu_mhz",
        "shading_unit",
        "texture_mapping_units_tmu",
        "render_output_units_rop"
    ]

    gpu_percentiles = pd.DataFrame({
        column: calculate_percentile(df[column])
        for column in gpu_columns
    }, index=df.index)

    return gpu_percentiles.mean(
        axis=1,
        skipna=False
    )


def calculate_specification_score(df: pd.DataFrame) -> pd.Series:
    """
    Rata-rata CPU, GPU, RAM, dan Storage.
    Semua komponen harus tersedia.
    """
    score_columns = [
        "cpu_percentile",
        "gpu_percentile",
        "ram_percentile",
        "storage_percentile"
    ]

    return df[score_columns].mean(
        axis=1,
        skipna=False
    )


def calculate_relative_value_score(df: pd.DataFrame) -> pd.Series:
    """
    Relative Value Score =
    Specification Score - Price Percentile.
    """
    return (
        df["specification_score"]
        - df["price_percentile"]
    )


def calculate_laptop_scores(df: pd.DataFrame) -> pd.DataFrame:
    """
    Menghitung seluruh komponen scoring laptop.
    DataFrame asli tidak dimodifikasi.
    """
    result = df.copy()

    # 1. Membersihkan PassMark untuk keperluan scoring
    valid_passmark = clean_passmark(
        result["hasil_passmark"]
    )

    # 2. CPU Score
    result["cpu_percentile"] = calculate_percentile(
        valid_passmark
    )

    # 3. GPU Proxy Score
    result["gpu_percentile"] = calculate_gpu_score(result)

    # 4. RAM Score
    result["ram_percentile"] = calculate_percentile(
        result["ram_gb"]
    )

    # 5. Storage Score
    result["storage_percentile"] = calculate_percentile(
        result["penyimpanan_internal_gb"]
    )

    # 6. Price Percentile
    result["price_percentile"] = calculate_percentile(
        result["price"]
    )

    # 7. Specification Score
    result["specification_score"] = (
        calculate_specification_score(result)
    )

    # 8. Relative Value Score
    result["relative_value_score"] = (
        calculate_relative_value_score(result)
    )

    return result
