import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Urutan dan warna kelompok (dipakai di metric, scatter plot, dan legend)
CLUSTER_ORDER = [
    "Standard Budget",
    "Standard Premium",
    "Performance Budget",
    "Performance Premium",
]

CLUSTER_COLORS = {
    "Standard Budget": "#4C78A8",
    "Standard Premium": "#F2A541",
    "Performance Budget": "#59A96A",
    "Performance Premium": "#A678B4",
}

def render():

    st.title("Modeling & Clustering")

    # =====================================
    # 1. LOAD HASIL CLUSTERING
    # =====================================

    file_path = "data/processed/clustered_laptops.csv"

    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        st.error("File hasil clustering tidak ditemukan.")
        return

    required_columns = [
        "nama_laptop",
        "price",
        "kelompok_spesifikasi",
        "kategori_harga",
        "nama_cluster",
        "hasil_passmark_tunggal",
        "hasil_passmark",
        "ram_gb",
        "penyimpanan_internal_gb"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        st.error(f"Kolom tidak ditemukan: {missing_columns}")
        return

 
    # =====================================
    # 2. PERSIAPAN DATA VISUALISASI
    # =====================================

    feature_columns = [
        "hasil_passmark_tunggal",
        "hasil_passmark",
        "ram_gb",
        "penyimpanan_internal_gb",
    ]

    plot_df = df.copy()

    for col in ["price"] + feature_columns:
        plot_df[col] = pd.to_numeric(plot_df[col], errors="coerce")

    # =====================================
    # 3. MENGHITUNG SKOR SPESIFIKASI
    # =====================================

    valid_features = plot_df[feature_columns].notna().all(axis=1)

    if not valid_features.any():
        st.error("Tidak ada data fitur spesifikasi yang valid.")
        return

    spec_data = plot_df.loc[
        valid_features, feature_columns
    ]

    # Standardisasi fitur
    spec_scaled = (
        spec_data - spec_data.mean()
    ) / spec_data.std(ddof=1)

    # Rata-rata empat fitur terstandardisasi
    plot_df["spec_score"] = np.nan

    plot_df.loc[
        valid_features, "spec_score"
    ] = spec_scaled.mean(axis=1)

    # Harga dalam juta rupiah
    plot_df["price_juta"] = plot_df["price"] / 1_000_000

    # Median harga dari seluruh data dengan harga valid
    median_price = plot_df["price"].median() / 1_000_000

    # Hanya observasi yang memiliki harga dan skor spesifikasi
    plot_df = plot_df.dropna(
        subset=["price_juta", "spec_score", "nama_cluster"]
    )

    if plot_df.empty:
        st.error("Tidak ada data yang dapat divisualisasikan.")
        return

    # =====================================
    # 4. RINGKASAN JUMLAH LAPTOP PER KELOMPOK
    # =====================================

    st.subheader("Hasil Clustering Laptop")
    st.caption(
        "Sebaran harga laptop berdasarkan skor spesifikasi "
        "dan kelompok hasil clustering."
    )

    counts = plot_df["nama_cluster"].value_counts()
    metric_cols = st.columns(4)

    for col, name in zip(metric_cols, CLUSTER_ORDER):
        n = int(counts.get(name, 0))
        share = n / len(plot_df) * 100
        col.metric(
            name, 
            f"{n:,} laptop", 
            f"{share:.1f}% dari data", 
            delta_color="off"
        )
    
    # =====================================
    # 5. INTERACTIVE SCATTER PLOT
    # =====================================

    # Membuat scatter plot interaktif dengan Plotly
    fig = px.scatter(
        plot_df,
        x="spec_score",
        y="price_juta",
        color="nama_cluster",

        # Nama laptop yang muncul saat hover
        hover_name="nama_laptop",

        # Informasi tambahan pada tooltip
        hover_data={
            "price": ":,.0f",
            "hasil_passmark_tunggal": ":,.0f",
            "hasil_passmark": ":,.0f",
            "ram_gb": ":.0f",
            "penyimpanan_internal_gb": ":.0f",
            "spec_score": ":.2f",
            "price_juta": False,
            "nama_cluster": True,
        },

        color_discrete_map=CLUSTER_COLORS,
        category_orders={
            "nama_cluster": CLUSTER_ORDER
        },

        labels={
            "spec_score": "Specification Score",
            "price_juta": "Price (Million IDR)",
            "nama_cluster": "Laptop Category",
            "price": "Harga (IDR)",
            "hasil_passmark_tunggal": "PassMark Single Thread",
            "hasil_passmark": "PassMark",
            "ram_gb": "RAM (GB)",
            "penyimpanan_internal_gb": "Internal Storage (GB)",
        }
    )

    # Garis median harga
    fig.add_hline(
        y=median_price,
        line_dash="dash",
        line_color="#475569",
        line_width=1.3,
    )

    # Label zona PREMIUM
    fig.add_annotation(
        x=0.99,
        y=median_price,
        xref="paper",
        yref="y",
        text="<b>PREMIUM ↑</b>",
        showarrow=False,
        xanchor="right",
        yanchor="bottom",
        yshift=6,
        font=dict(size=11, color="#606A79"),
    )

    # Label zona BUDGET
    fig.add_annotation(
        x=0.99,
        y=median_price,
        xref="paper",
        yref="y",
        text="<b>BUDGET ↓</b>",
        showarrow=False,
        xanchor="right",
        yanchor="top",
        yshift=-6,
        font=dict(size=11, color="#606A79"),
    )

    # Pengaturan tampilan titik
    fig.update_traces(
        marker=dict(
            size=8,
            opacity=0.7,
            line=dict(
                color="white",
                width=0.3
            )
        ),
        hoverlabel=dict(
            bgcolor="white",
            font=dict(
                family="Arial",
                size=13,
                color="#1E293B"
            ),
            bordercolor="#CBD5E1"
        )
    )

    # Pengaturan layout
    fig.update_layout(
        title=dict(
            text="Harga vs Kemampuan Spesifikasi Laptop",
            x=0,
            xanchor="left",
            font=dict(
                size=19,
                color="#1E293B"
            )
        ),

        xaxis_title="Skor Spesifikasi",
        yaxis_title="Harga (juta rupiah)",

        height=600,
        plot_bgcolor="white",
        paper_bgcolor="white",

        font=dict(
            family="Arial",
            size=12,
            color="#334155"
        ),

        legend=dict(
            title="Kelompok Laptop",
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.02
        ),

        hovermode="closest",
        margin=dict(
            l=60,
            r=180,
            t=75,
            b=70
        )
    )

    # Pengaturan sumbu
    fig.update_yaxes(
        rangemode="tozero",
        showgrid=True,
        gridcolor="#E2E8F0",
        zeroline=False
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#E2E8F0",
        zeroline=False
    )

    # Tampilkan scatter plot
    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.caption(
        f"Garis putus-putus menunjukkan median harga sebesar "
        f"Rp{median_price:.1f} juta. Skor spesifikasi merupakan rata-rata "
        "empat fitur yang telah distandardisasi."
    )

    # =====================================
    # 6. FLOWCHART PROSES PEMODELAN
    # =====================================

    st.divider()
    st.subheader("Alur Proses Pemodelan")

    # Palet per tahap: (warna isi, warna garis)
    PALET = {
        "data":     ("#E2E8F0", "#94A3B8"),
        "fitur":    ("#E0F2FE", "#38A3D1"),
        "cluster":  ("#FEF3C7", "#D6A443"),
        "hasil":    ("#DCFCE7", "#65A875"),
        "harga":    ("#F3E8FF", "#A78BCA"),
        "final":    ("#E5F3E9", "#5A9367"),
    }

    def node(nid, label, tahap, penwidth=1.4):
        fill, border = PALET[tahap]
        return (
            f'{nid} [label="{label}", '
            f'fillcolor="{fill}", color="{border}", penwidth={penwidth}];'
        )

    nodes = "\n".join([
        node("A", "Dataset\\nPreprocessing", "data"),
        node("B", "Seleksi 4 Fitur\\nPassmark, RAM, Storage", "fitur"),
        node("C", "Validasi\\nData", "fitur"),
        node("D", "Standardisasi\\nFitur", "fitur"),
        node("E", "Evaluasi Silhouette\\nK = 2–8", "cluster"),
        node("F", "K-Means\\nK = 2", "cluster"),
        node("G", "Profil Cluster\\nStandard / Performance", "hasil"),
        node("H", "Skor Spesifikasi\\nRata-rata fitur z-score", "hasil"),
        node("I", "Segmentasi Harga\\nMedian: Budget / Premium", "harga"),
        node("J", "Kombinasi\\n4 Kelompok Laptop", "final", penwidth=2.0),
    ])

    flowchart = """
    digraph G {

        graph [
            rankdir=TB,
            bgcolor="transparent",
            nodesep=0.35,
            ranksep=0.60,
            margin=0,
            pad=0.05,
            splines=ortho,
            newrank=true
        ];

        node [
            shape=box,
            style="rounded,filled",
            fontname="Helvetica",
            fontsize=10,
            fontcolor="#1E293B",
            fixedsize=true,
            width=2.1,
            height=0.75
        ];

        edge [
            color="#94A3B8",
            arrowsize=0.7,
            penwidth=1.4
        ];

        __NODES__

        { rank=same; A; B; C; D; E; }
        { rank=same; J; I; H; G; F; }

        A -> B -> C -> D -> E;
        E -> F [weight=10];

        J -> I -> H -> G -> F [style=invis];

        A -> J [style=invis, weight=10];
        B -> I [style=invis, weight=10];
        C -> H [style=invis, weight=10];
        D -> G [style=invis, weight=10];

        F -> G [constraint=false];
        G -> H [constraint=false];
        H -> I [constraint=false];
        I -> J [constraint=false];
    }
    """.replace("__NODES__", nodes)

    try:
        st.graphviz_chart(flowchart, width="stretch")
    except Exception:
        st.markdown("""
        Dataset → Seleksi Fitur → Validasi → Standardisasi → Evaluasi Silhouette
        → K-Means (K=2) → Profil Cluster → Skor Spesifikasi
        → Segmentasi Harga → 4 Kelompok Laptop
        """)

    # Legend warna yang cocok dengan node
    legend_items = [
        ("data", "Data"),
        ("fitur", "Persiapan fitur"),
        ("cluster", "Clustering"),
        ("hasil", "Interpretasi"),
        ("harga", "Segmentasi harga"),
    ]

    legend_html = "".join(
        f'<span style="display:inline-flex;align-items:center;margin-right:18px;">'
        f'<span style="width:14px;height:14px;border-radius:4px;'
        f'background:{PALET[k][0]};border:1.5px solid {PALET[k][1]};'
        f'display:inline-block;margin-right:6px;"></span>'
        f'<span style="font-size:0.85rem;opacity:0.75;">{teks}</span></span>'
        for k, teks in legend_items
    )

    st.markdown(
        f'<div style="margin-top:6px;">{legend_html}</div>',
        unsafe_allow_html=True,
    )