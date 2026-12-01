
import pandas as pd


def calculate_percentile(series: pd.Series) -> pd.Series:
    """
    Menghitung percentile rank setiap laptop.
    Nilai yang lebih besar memperoleh persentil lebih tinggi.
    """
    numeric_series = pd.to_numeric(series, errors="coerce")

    return numeric_series.rank(
        method="average",
        pct=True
    ) * 100


def calculate_gpu_score(df: pd.DataFrame) -> pd.Series:
    """
    Menghitung GPU Proxy Score berdasarkan empat indikator:
    - turbo_gpu_mhz
    - shading_unit
    - texture_mapping_units_tmu
    - render_output_units_rop

    Setiap indikator memiliki bobot 25%.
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

    return gpu_percentiles.mean(axis=1)


def calculate_laptop_scores(df: pd.DataFrame) -> pd.DataFrame:
    """
    Menghitung Specification Score dan Relative Value Score.

    Persentil dihitung berdasarkan seluruh data yang diberikan.
    """
    result = df.copy()

    # 1. CPU Percentile
    result["cpu_percentile"] = calculate_percentile(
        result["hasil_passmark"]
    )

    # 2. GPU Proxy Score
    result["gpu_percentile"] = calculate_gpu_score(result)

    # 3. RAM Percentile
    result["ram_percentile"] = calculate_percentile(
        result["ram_gb"]
    )

    # 4. Storage Percentile
    result["storage_percentile"] = calculate_percentile(
        result["penyimpanan_internal_gb"]
    )

    # 5. Price Percentile
    result["price_percentile"] = calculate_percentile(
        result["price"]
    )

    # 6. Specification Score
    result["specification_score"] = (
        result["cpu_percentile"]
        + result["gpu_percentile"]
        + result["ram_percentile"]
        + result["storage_percentile"]
    ) / 4

    # 7. Relative Value Score
    result["relative_value_score"] = (
        result["specification_score"]
        - result["price_percentile"]
    )

    return result
