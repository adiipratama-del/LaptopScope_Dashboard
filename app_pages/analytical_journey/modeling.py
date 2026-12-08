"""Page 03 — K-Means modeling and price segmentation."""
from __future__ import annotations
import plotly.express as px
import base64
import html
import math
from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st
from src.components.dashboard import _data, _model_results
from src.analysis.modeling import FEATURE_COLUMNS
from src.analysis.scoring import calculate_laptop_scores
ASSETS = Path(__file__).resolve().parents[2] / 'assets'
ORDER = ['Standard Budget','Standard Premium','Performance Budget','Performance Premium']
COLORS = ['#78B9F9','#3781FC','#8260D8','#0B2CB1']

def esc(value):
    return html.escape(str(value), quote=True)

def fmt(value, decimals=0):
    if pd.isna(value):
        return '—'
    return f'{value:,.{decimals}f}'.replace(',', '_').replace('.', ',').replace('_', '.')

def price(value, decimals=1):
    return '—' if pd.isna(value) else f'Rp{fmt(value/1e6, decimals)} jt'

def svg_image(body, viewbox, alt, css='mo-chart'):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" '
           'font-family="DM Sans, Arial, sans-serif" font-size="14" fill="#354A6B">'
           f'{body}</svg>')
    encoded = base64.b64encode(svg.encode()).decode()
    return f'<img class="{css}" src="data:image/svg+xml;base64,{encoded}" alt="{esc(alt)}"/>'

def icon(name):
    paths = {
        'laptop':'<rect x="4" y="4" width="16" height="12" rx="2"/><path d="m4 17-2 4h20l-2-4M9 21h6"/>',
        'cube':'<path d="m12 2 9 5v10l-9 5-9-5V7l9-5Zm0 10 9-5M12 12 3 7m9 5v10"/>',
        'tag':'<path d="M3 3h8l10 10-8 8L3 11V3Z"/><circle cx="7.5" cy="7.5" r="1"/>',
        'db':'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 4 16 4 16 0V5M4 12c0 4 16 4 16 0"/>',
        'bulb':'<path d="M9 18h6m-5 4h4M8 15a7 7 0 1 1 8 0l-1 3H9l-1-3Z"/>',
        'info':'<circle cx="12" cy="12" r="9"/><path d="M12 11v6m0-10v.1"/>',
    }
    color = '#FFE096' if name == 'bulb' else '#1951FC'
    return svg_image(f'<g fill="none" stroke="{color}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</g>', '0 0 24 24', '', 'mo-icon')

def kpi(name, value, label):
    return f'<div class="mo-kpi"><span class="mo-kpi-icon">{icon(name)}</span><div><strong>{esc(value)}</strong><small>{esc(label)}</small></div></div>'

def table(headers, rows, classes=''):
    head=''.join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body=''.join('<tr>'+''.join(f'<td title="{esc(v)}">{esc(v)}</td>' for v in row)+'</tr>' for row in rows)
    return f'<table class="mo-table {classes}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'

def detail(label,title,content):
    return f'<details class="mo-detail"><summary><span class="mo-open-label">{esc(label)} ↗</span><span class="mo-close-label">Tutup detail ×</span></summary><div class="mo-detail-panel"><h3>{esc(title)}</h3>{content}<p class="mo-detail-help">Gunakan tombol Tutup detail untuk kembali.</p></div></details>'

def note(text):
    return f'<div class="mo-note">{icon("info")}<span>{esc(text)}</span></div>'

def panel(title, chip, content, foot='', extra='', cls=''):
    return f'<article class="mo-panel {cls}"><div class="mo-panel-head"><h2>{esc(title)}</h2>{extra or (f"<span class=\"mo-chip\">{esc(chip)}</span>" if chip else "")}</div>{content}{foot}</article>'

def donut(counts):
    total=int(counts.sum()); radius=63; circumference=2*math.pi*radius; offset=0
    out=['<circle cx="90" cy="90" r="63" fill="none" stroke="#EAF1FF" stroke-width="25"/>']
    for (name,n),color in zip(counts.items(),COLORS):
        length=circumference*n/total
        out.append(f'<circle cx="90" cy="90" r="63" fill="none" stroke="{color}" stroke-width="25" stroke-dasharray="{length:.5f} {circumference-length:.5f}" stroke-dashoffset="{-offset:.5f}" transform="rotate(-90 90 90)"/>')
        offset+=length
    out.append(f'<text x="90" y="90" text-anchor="middle" font-size="32" font-weight="800" fill="#03195B">{int((counts>0).sum())}</text><text x="90" y="110" text-anchor="middle" font-size="14">Segmen</text>')
    return svg_image(''.join(out),'0 0 180 180','Distribusi segmen: '+', '.join(f'{n}: {v}' for n,v in counts.items()))


def scatter(data, median):
    plot_data = data.copy()

    # Kolom harga dalam juta rupiah untuk sumbu Y
    plot_data["_harga_juta"] = plot_data["price"] / 1e6

    # Gunakan nama laptop sebagai identitas titik
    if "nama_laptop" in plot_data.columns:
        name_column = "nama_laptop"
    else:
        name_column = "_nama_laptop"
        plot_data[name_column] = [
            f"Laptop {i + 1}" for i in range(len(plot_data))
        ]

    # Deteksi kolom brand jika tersedia
    brand_candidates = ["brand", "merek", "Brand", "Merk"]
    brand_column = next(
        (col for col in brand_candidates if col in plot_data.columns),
        None
    )
    # Siapkan informasi brand untuk tooltip
    if brand_column:
        plot_data["_brand_tooltip"] = (
            plot_data[brand_column]
            .fillna("Tidak tersedia")
            .astype(str)
        )
    else:
        plot_data["_brand_tooltip"] = "Tidak tersedia"

    hover_columns = {
        "price": ":,.0f",
        "spec_index": ":.3f",
        "nama_cluster": True
    }

    if brand_column:
        hover_columns[brand_column] = True

    fig = px.scatter(
        plot_data,
        x="spec_index",
        y="_harga_juta",
        color="nama_cluster",
        color_discrete_map=dict(zip(ORDER, COLORS)),
        hover_name=name_column,
        hover_data=hover_columns,
        category_orders={"nama_cluster": ORDER},
        labels={
            "spec_index": "Indeks spesifikasi (rata-rata Z-score)",
            "_harga_juta": "Harga (Rp juta)",
            "nama_cluster": "Segmen",
            "price": "Harga (Rp)",
            "spec_index": "Indeks spesifikasi"
        }
    )

    # Garis median harga
    fig.add_hline(
        y=median / 1e6,
        line_dash="dash",
        line_color="#03195B",
        line_width=1.3,
        annotation_text="Median harga",
        annotation_position="top right"
    )

    fig.update_traces(
        marker=dict(
            size=6,
            opacity=0.7
        )
    )

    fig.update_layout(
        dragmode=False,
        height=260,
        margin=dict(l=42, r=12, t=35, b=40),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans, Arial, sans-serif",
            size=10,
            color="#354A6B"
        ),
        legend=dict(
            title="Segmen",
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5,
            font=dict(size=9)
        ),
        xaxis=dict(
            showgrid=True,
            gridcolor="#E5EDF8",
            zeroline=False
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#E5EDF8",
            zeroline=False
        ),
        hoverlabel=dict(
            bgcolor="white",
            font_size=11,
            font_family="DM Sans, Arial"
        )
    )


    # Plotly dikembalikan sebagai HTML interaktif
    return fig.to_html(
    full_html=False,
    include_plotlyjs=True,
    config={
        "displayModeBar": False,
        "scrollZoom": False,
        "doubleClick": False,
        "responsive": True
    }
)


def gauge(score):
    # Full silhouette domain -1 to +1, with a zero marker.
    theta=math.pi*(1-(score+1)/2); cx,cy,r=105,95,72
    x=cx+r*math.cos(theta); y=cy-r*math.sin(theta)
    arc=f'M33 95 A72 72 0 0 1 {x:.2f} {y:.2f}'
    out=f'<path d="M33 95 A72 72 0 0 1 177 95" stroke="#DCE7F5" stroke-width="15" fill="none"/><path d="{arc}" stroke="#3781FC" stroke-width="15" fill="none"/><path d="M105 12V31" stroke="#03195B" stroke-width="1.5"/><circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="#03195B"/><text x="105" y="84" text-anchor="middle" font-size="27" font-weight="800" fill="#03195B">{fmt(score,3)}</text><text x="105" y="102" text-anchor="middle" font-size="11">Silhouette Score</text><text x="33" y="118" text-anchor="middle" font-size="11">−1</text><text x="105" y="9" text-anchor="middle" font-size="10">0</text><text x="177" y="118" text-anchor="middle" font-size="11">+1</text>'
    return svg_image(out,'0 0 210 124',f'Silhouette {fmt(score,3)}, rentang -1 sampai +1')


def evaluation_plot(evaluation, col, title, color):
    xs=evaluation.K.to_numpy(float); ys=evaluation[col].to_numpy(float); lo=min(0,float(ys.min())); hi=max(float(ys.max())*1.1,.001); x0,y0,w,h=58,25,290,110
    xp=lambda x:x0+(x-xs.min())/max(1,xs.max()-xs.min())*w
    yp=lambda y:y0+h-(y-lo)/(hi-lo)*h
    out=[f'<text x="180" y="14" text-anchor="middle" font-weight="700">{esc(title)}</text>']
    for yy in np.linspace(lo,hi,4):
        p=yp(yy); out.append(f'<path d="M{x0} {p}H{x0+w}" stroke="#E5EDF8"/><text x="{x0-5}" y="{p+4}" text-anchor="end" font-size="11">{fmt(yy,2 if col=="Silhouette Score" else 0)}</text>')
    out.append('<polyline points="'+' '.join(f'{xp(x):.2f},{yp(y):.2f}' for x,y in zip(xs,ys))+f'" fill="none" stroke="{color}" stroke-width="2.5"/>')
    for x,y in zip(xs,ys):
        out.append(f'<circle cx="{xp(x)}" cy="{yp(y)}" r="4" fill="{color}"/><text x="{xp(x)}" y="151" text-anchor="middle" font-size="12">{int(x)}</text>')
    out.append('<text x="205" y="169" text-anchor="middle" font-size="12">Jumlah cluster (K)</text>')
    return svg_image(''.join(out),'0 0 370 175',title)


def performance_budget_insight(data, total):
    # Score the full clustered dataset before selecting a segment.
    scored = calculate_laptop_scores(data)
    budget = scored[scored.nama_cluster.eq("Performance Budget")]
    top = budget.dropna(subset=["relative_value_score"]).sort_values(
        ["relative_value_score", "price"], ascending=[False, True], kind="stable"
    ).head(3)
    rows = []
    for i, (_, r) in enumerate(top.iterrows(), 1):
        value = ("+" if r.relative_value_score > 0 else "") + fmt(r.relative_value_score, 2)
        rows.append(f'<div class="mo-top-row"><span class="mo-top-rank">{i:02}</span>'
                    f'<div class="mo-top-name"><b title="{esc(r.nama_laptop)}">{esc(r.nama_laptop)}</b>'
                    f'<small>RAM {fmt(r.ram_gb)} GB · Storage {fmt(r.penyimpanan_internal_gb)} GB</small></div>'
                    f'<div class="mo-top-value"><b>{price(r.price, 2)}</b><small>RVS {value}</small></div></div>')
    if not rows:
        rows.append('<p>Belum ada laptop Performance Budget dengan skor lengkap.</p>')
    return (f'<article class="mo-feature mo-top-feature"><span class="mo-feature-tag">{icon("bulb")} Key Insight</span>'
            f'<h2>Top {len(top)} Performance Budget</h2>'
            f'<p>{fmt(len(budget))} laptop · {fmt(len(budget)/total*100,1)}% laptop tersegmentasi · Urutan RVS tertinggi.</p>'
            f'<div class="mo-top-list">{"".join(rows)}</div>'
            '<a href="laptop-finder?segment=Performance%20Budget" target="_top">Eksplorasi Performance Budget →</a></article>')


def _modeling_html(results):
    data=results['clustered_data'].copy(); evaluation=results['evaluation']; k=int(results['selected_k']); score=float(results['silhouette']); best=int(evaluation.loc[evaluation['Silhouette Score'].idxmax(),'K'])
    data['price']=pd.to_numeric(data.price,errors='coerce'); median=data.price.median()
    data['spec_index']=results['scaler'].transform(data[FEATURE_COLUMNS]).mean(axis=1)
    valid=data[data.price.notna() & data.nama_cluster.isin(ORDER)].copy()
    if valid.empty: return '<p>Tidak ada segmen harga yang dapat ditampilkan.</p>'
    counts=valid.nama_cluster.value_counts().reindex(ORDER,fill_value=0); total=len(valid); segs=int((counts>0).sum()); standard=int(data.kelompok_spesifikasi.eq('Standard').sum()); performance=int(data.kelompok_spesifikasi.eq('Performance').sum())
    legends=''.join(f'<div class="mo-legend-row"><i style="background:{c}"></i><span>{esc(n)}<small>{fmt(v)} laptop</small></span><b>{fmt(v/total*100,1)}%</b></div>' for (n,v),c in zip(counts.items(),COLORS))
    mini_legend=''.join(f'<span><i style="background:{c}"></i>{esc(n)}</span>' for n,c in zip(ORDER,COLORS))
    summary=f'<div class="mo-donut-layout"><div class="mo-chart-wrap">{donut(counts)}</div><div class="mo-legend">{legends}</div></div>'
    profiles=[]; rows=[]
    for n,c in zip(ORDER,COLORS):
        sub=valid[valid.nama_cluster.eq(n)]; med=sub[['price','ram_gb','penyimpanan_internal_gb','hasil_passmark_tunggal','hasil_passmark']].median()
        profiles.append(f'<div class="mo-profile" style="border-left-color:{c}"><div><b>{esc(n)}</b><small>{fmt(len(sub))} laptop · {fmt(len(sub)/total*100,1)}%</small></div><div><b>{price(med.price,2)}</b><small>RAM {fmt(med.ram_gb)} GB · {fmt(med.penyimpanan_internal_gb)} GB</small></div></div>')
        rows.append((n,fmt(len(sub)),price(med.price,2),fmt(med.ram_gb),fmt(med.penyimpanan_internal_gb),fmt(med.hasil_passmark_tunggal),fmt(med.hasil_passmark)))
    profile_detail=detail('Detail','Profil median tiap segmen',table(['Segmen','Jumlah','Harga','RAM (GB)','Storage (GB)','CPU single','CPU multi'],rows,'mo-full-table')+f'<p>Budget: harga di bawah median {price(median,2)}; Premium: harga sama dengan atau di atas median. Median dihitung untuk seluruh dataset, bukan per cluster.</p>')
    method=detail('Metode','Metode segmentasi dan indeks spesifikasi','<p>K-Means hanya menggunakan CPU PassMark single, CPU PassMark multi, RAM, dan storage. Harga tidak dipakai sebagai fitur clustering. StandardScaler menstandarkan empat fitur. Cluster dengan rerata median Z-score terbesar dilabeli Performance; lainnya Standard.</p><p>Indeks scatter adalah rata-rata empat Z-score, bukan skor 0–100 atau benchmark. CPU diwakili dua fitur. Harga membagi masing-masing cluster dengan median harga keseluruhan. Empat segmen bukan empat cluster K-Means.</p>')
    eval_detail=detail('Detail evaluasi','Evaluasi K-Means: K = 2–8',f'<div class="mo-eval-charts">{evaluation_plot(evaluation,"Silhouette Score","Silhouette Score","#1951FC")}{evaluation_plot(evaluation,"Inertia","Elbow / Inertia","#3781FC")}</div>'+table(['K','Inertia','Silhouette Score'],[(int(r.K),fmt(r.Inertia,2),fmt(r['Silhouette Score'],4)) for _,r in evaluation.iterrows()],'mo-full-table')+f'<p>Model aktif K = {k}. Silhouette tertinggi dalam rentang uji: K = {best}. Skor pada rentang −1 hingga +1; semakin tinggi menunjukkan pemisahan yang lebih baik. Inertia menurun dengan bertambahnya K, bukan kriteria tunggal pemilihan.</p>')
    pipe_detail=detail('Metode','Pipeline pemodelan','<p>Seleksi 4 fitur → validasi numerik, finite, non-negatif dan tanpa missing → StandardScaler → K-Means (random state 42, n_init 10) → evaluasi K = 2–8 → profil cluster → segmentasi harga berdasarkan median keseluruhan.</p><p>Label Standard dan Performance bersifat relatif dalam dataset, bukan klasifikasi kemampuan absolut.</p>')
    pipeline=''.join(f'<div class="mo-pipe-step"><span class="mo-kpi-icon">{icon(ic)}</span><b>{title}</b><small>{sub}</small></div>' for ic,title,sub in [('db','Data','4 fitur'),('cube','Scaling','StandardScaler'),('tag','K-Means',f'K = {k}'),('info','Evaluasi','Silhouette')])
    kpis=''.join([kpi('cube',str(k),'Selected K'),kpi('info',fmt(score,3),'Silhouette Score'),kpi('tag',str(segs),'Segmen harga & spek'),kpi('laptop',fmt(len(data)),'Total laptop')])
    largest=counts.idxmax(); largest_pct=counts.max()/total*100
    return f'''<main class="mo-page"><header class="mo-header"><div class="mo-title"><div class="mo-breadcrumb">Analysis &nbsp;/&nbsp; Modeling</div><h1>Modeling</h1><p>Segmentasi laptop berdasarkan spesifikasi dan harga menggunakan K-Means.</p></div><div class="mo-kpis">{kpis}</div></header><section class="mo-grid">
    {panel('Ringkasan Segmentasi','',summary,note(f'{k} cluster spesifikasi → {segs} segmen harga dan spesifikasi.'),extra=method)}
    {panel('Visualisasi Segmen','',f'<div class="mo-chart-wrap">{scatter(valid,median)}</div>')}
    {panel('Profil Segmen','',f'<div class="mo-profiles">{"".join(profiles)}</div>',note(f'Median harga pemisah: {price(median,2)}.'),extra=profile_detail)}
    {panel('Modeling Pipeline','',f'<div class="mo-pipeline">{pipeline}</div>',note('Harga digunakan setelah clustering.'),extra=pipe_detail)}
    {panel('Evaluasi Model','',f'<div class="mo-eval"><div class="mo-chart-wrap">{gauge(score)}</div><div><b>K = {k}</b><p>{"Silhouette tertinggi dari K yang diuji." if k==best else f"Silhouette tertinggi pada K = {best}."}</p><small>K diuji: 2–8</small></div></div>',extra=eval_detail)}
    {performance_budget_insight(data,total)}</section></main>'''


def render():
    results = _model_results(_data())
    css = (ASSETS / "modeling.css").read_text(encoding="utf-8")

    page_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">

        <style>
            html, body {{
                margin: 0;
                padding: 0;
                background: transparent;
                overflow: auto;
            }}

            {css}

            .mo-chart-wrap .plotly-graph-div {{
                width: 100% !important;
                height: 100% !important;
                min-height: 0 !important;
            }}

            .mo-chart-wrap .js-plotly-plot,
            .mo-chart-wrap .plot-container,
            .mo-chart-wrap .svg-container {{
                max-width: 100% !important;
                max-height: 100% !important;
            }}
        </style>
    </head>
    <body>
        {_modeling_html(results)}

        <script>
            window.addEventListener("load", function() {{
                document.querySelectorAll(".plotly-graph-div").forEach(function(plot) {{
                    const wrap = plot.closest(".mo-chart-wrap");
                    if (!wrap) return;
                    const resize = () => {{
                        const h = Math.floor(wrap.clientHeight);
                        const w = Math.floor(wrap.clientWidth);
                        if (h > 0 && w > 0 && (plot.layout.height !== h || plot.layout.width !== w)) {{
                            Plotly.relayout(plot, {{height: h, width: w}});
                        }}
                    }};
                    resize();
                    new ResizeObserver(resize).observe(wrap);
                }});
            }});
        </script>
    </body>
    </html>
    """

    with st.container(key="modeling-interactive"):
        st.html("""<style>
        .st-key-modeling-interactive {gap:0!important;}
        .st-key-modeling-interactive iframe {
            height: max(520px, calc(100dvh - 120px)) !important;
            width:100%!important;
            border:0!important;
        }
        </style>""")
        st.components.v1.html(page_html, height=620, scrolling=True)
