import pandas as pd
import numpy as np
from pathlib import Path

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score


# ==========================================
# 1. CONFIGURATION
# ==========================================

FEATURE_COLUMNS = [
    "hasil_passmark_tunggal",  # CPU PassMark
    "hasil_passmark",          # GPU PassMark
    "ram_gb",
    "penyimpanan_internal_gb"
]

RANDOM_STATE = 42


# ==========================================
# 2. DATA VALIDATION
# ==========================================

def validate_features(
    df: pd.DataFrame,
    feature_columns: list[str] = FEATURE_COLUMNS
):
    """Memeriksa kesiapan data sebelum clustering."""

    missing_columns = [
        col for col in feature_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Kolom tidak ditemukan: {missing_columns}"
        )

    X = df[feature_columns].copy()

    if X.isnull().any().any():
        raise ValueError(
            "Terdapat missing values pada fitur clustering."
        )

    if not np.isfinite(X.to_numpy(dtype=float)).all():
        raise ValueError(
            "Terdapat nilai non-finite pada fitur clustering."
        )

    if (X < 0).any().any():
        raise ValueError(
            "Terdapat nilai negatif pada fitur clustering."
        )

    if (X.nunique() <= 1).any():
        raise ValueError(
            "Terdapat fitur dengan nilai konstan."
        )

    return X


# ==========================================
# 3. K-MEANS MODELING
# ==========================================

def fit_kmeans(
    df: pd.DataFrame,
    feature_columns: list[str] = FEATURE_COLUMNS,
    n_clusters: int = 2,
    random_state: int = RANDOM_STATE,
):
    """Melakukan standardisasi dan fitting K-Means."""

    X = validate_features(df, feature_columns)

    if not 2 <= n_clusters < len(X):
        raise ValueError(
            "Jumlah cluster harus minimal 2 dan lebih kecil "
            "dari jumlah observasi."
        )

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = KMeans(
        n_clusters=n_clusters,
        random_state=random_state,
        n_init=10,
    )

    labels = model.fit_predict(X_scaled)
    score = silhouette_score(X_scaled, labels)

    return {
        "labels": labels,
        "model": model,
        "scaler": scaler,
        "silhouette": score,
        "inertia": model.inertia_,
        "feature_columns": feature_columns,
    }


# ==========================================
# 4. MODEL EVALUATION
# ==========================================

def evaluate_kmeans(
    df: pd.DataFrame,
    feature_columns: list[str] = FEATURE_COLUMNS,
    k_values: list[int] | None = None,
    random_state: int = RANDOM_STATE,
):
    """Membandingkan K-Means berdasarkan Inertia
    dan Silhouette Score."""

    if k_values is None:
        k_values = [2, 3, 4, 5, 6, 7, 8]

    X = validate_features(df, feature_columns)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    results = []

    for k in k_values:

        if not 2 <= k < len(X):
            continue

        model = KMeans(
            n_clusters=k,
            random_state=random_state,
            n_init=10,
        )

        labels = model.fit_predict(X_scaled)

        results.append({
            "K": k,
            "Inertia": model.inertia_,
            "Silhouette Score": silhouette_score(
                X_scaled, labels
            )
        })

    return pd.DataFrame(results)


# ==========================================
# 5. PRICE SEGMENTATION
# ==========================================

def add_price_segments(
    df: pd.DataFrame,
    labels: np.ndarray,
    scaler: StandardScaler | None = None,
    feature_columns: list[str] = FEATURE_COLUMNS,
    price_column: str = "price",
):
    """
    Membentuk empat kelompok laptop berdasarkan:
    1. Cluster spesifikasi hasil K-Means.
    2. Kategori harga berdasarkan median seluruh data.

    Cluster dengan karakteristik spesifikasi lebih tinggi
    diberi label Performance.
    """

    if len(df) != len(labels):
        raise ValueError(
            "Jumlah label tidak sama dengan jumlah baris data."
        )

    if price_column not in df.columns:
        raise ValueError(
            f"Kolom harga '{price_column}' tidak ditemukan."
        )

    X = validate_features(df, feature_columns)

    # Standardisasi fitur
    if scaler is None:
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
    else:
        X_scaled = scaler.transform(X)

    scaled_df = pd.DataFrame(
        X_scaled,
        columns=feature_columns,
        index=df.index
    )

    # Profil median setiap cluster dalam skala standar
    cluster_profile = scaled_df.groupby(
        pd.Series(labels, index=df.index)
    ).median()

    # Menentukan cluster dengan spesifikasi relatif lebih tinggi
    cluster_strength = cluster_profile.mean(axis=1)

    high_cluster = cluster_strength.idxmax()

    result = df.copy()
    result["cluster"] = labels

    result["kelompok_spesifikasi"] = np.where(
        result["cluster"] == high_cluster,
        "Performance",
        "Standard"
    )

    # Konversi harga menjadi numerik
    result[price_column] = pd.to_numeric(
        result[price_column],
        errors="coerce"
    )

    # Median harga seluruh laptop yang memiliki harga valid
    median_price = result[price_column].median()

    if pd.isna(median_price):
        raise ValueError(
            "Tidak terdapat harga valid untuk menentukan median."
        )

    result["kategori_harga"] = np.select(
        [
            result[price_column].isna(),
            result[price_column] < median_price
        ],
        [
            "Tidak Tersedia",
            "Budget"
        ],
        default="Premium"
    )

    # Membentuk nama empat kelompok
    result["nama_cluster"] = np.where(
        result["kategori_harga"] == "Tidak Tersedia",
        "Harga Tidak Tersedia",
        result["kelompok_spesifikasi"]
        + " "
        + result["kategori_harga"]
    )

    return result


# ==========================================
# 6. CLUSTER INTERPRETATION
# ==========================================

def summarize_clusters(
    df: pd.DataFrame,
    labels: np.ndarray,
    feature_columns: list[str] = FEATURE_COLUMNS,
):
    """Merangkum karakteristik masing-masing cluster."""

    if len(df) != len(labels):
        raise ValueError(
            "Jumlah label tidak sama dengan jumlah baris data."
        )

    data = df.copy()
    data["cluster"] = labels

    summary = data.groupby("cluster").agg(
        jumlah_laptop=("cluster", "size"),
        **{
            col: (col, "median")
            for col in feature_columns
        },
        **(
            {"median_harga": ("price", "median")}
            if "price" in data.columns else {}
        )
    ).reset_index()

    return summary


# ==========================================
# 7. SAVE CLUSTER RESULTS
# ==========================================

def save_cluster_results(
    df: pd.DataFrame,
    labels: np.ndarray,
    output_path: str = "data/processed/clustered_laptops.csv",
    scaler: StandardScaler | None = None,
):
    """
    Menyimpan dataset beserta hasil clustering
    dan empat kelompok berdasarkan harga.
    """

    result = add_price_segments(
        df=df,
        labels=labels,
        scaler=scaler,
    )

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    result.to_csv(path, index=False)

    return result
