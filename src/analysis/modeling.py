import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

def fit_kmeans(
    df: pd.DataFrame,
    feature_columns: list[str],
    n_clusters: int = 2,
    random_state: int = 42,
):
    """Fit K-Means on selected specification features, excluding price."""
    X = df[feature_columns].copy()
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = KMeans(
        n_clusters=n_clusters,
        random_state=random_state,
        n_init=10,
    )
    labels = model.fit_predict(X_scaled)
    score = silhouette_score(X_scaled, labels) if len(set(labels)) > 1 else None

    return {
        "labels": labels,
        "model": model,
        "scaler": scaler,
        "silhouette": score,
    }
