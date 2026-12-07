"""Page 02 — compact, data-backed preprocessing and exploratory analysis."""
from __future__ import annotations

import base64
import html
import math
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

from src.components.dashboard import _data, _raw
from src.data.preprocessing import get_constant_columns, get_data_quality_summary

ASSETS = Path(__file__).resolve().parents[2] / 'assets'
FEATURES = {
    'price': 'Harga', 'hasil_passmark_tunggal': 'CPU single',
    'hasil_passmark': 'CPU multi', 'turbo_gpu_mhz': 'GPU MHz',
    'ram_gb': 'RAM', 'penyimpanan_internal_gb': 'Storage',
    'berat_g': 'Berat', 'ukuran_layar_inch': 'Layar',
}


def esc(value):
    return html.escape(str(value), quote=True)


def fmt(value, decimals=0):
    if pd.isna(value):
        return '—'
    return f'{value:,.{decimals}f}'.replace(',', '_').replace('.', ',').replace('_', '.')


def price(value, decimals=1):
    return '—' if pd.isna(value) else f'Rp{fmt(value/1e6, decimals)} jt'


def brand_name(value):
    return {'Asus':'ASUS', 'Msi':'MSI', 'Hp':'HP', 'Lg':'LG'}.get(str(value), str(value))


def svg_image(body, viewbox, alt, css='ed-chart'):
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
    return svg_image(f'<g fill="none" stroke="{color}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</g>', '0 0 24 24', '', 'ed-icon')


def kpi(name, value, label):
    return f'<div class="ed-kpi"><span class="ed-kpi-icon">{icon(name)}</span><div><strong>{esc(value)}</strong><small>{esc(label)}</small></div></div>'


def histogram(prices):
    vals = prices.to_numpy(float)/1e6
    upper = max(10, int(math.ceil(vals.max()/10)*10))
    edges = np.arange(0, upper+10, 10)
    counts, _ = np.histogram(vals, bins=edges)
    pct = counts/len(vals)*100
    ymax = max(5, math.ceil(float(pct.max())/5)*5)
    x0,y0,w,h=52,10,399,146
    bw=w/len(pct)
    out=['<defs><linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#3781FC"/><stop offset="1" stop-color="#9FC5FF"/></linearGradient></defs>']
    for tick in np.linspace(0,ymax,5):
        y=y0+h-tick/ymax*h
        out.append(f'<path d="M{x0} {y:.2f}H{x0+w}" stroke="#E5EDF8"/><text x="{x0-6}" y="{y+4:.2f}" text-anchor="end">{fmt(tick,0 if tick.is_integer() else 1)}%</text>')
    for i,p in enumerate(pct):
        bh=p/ymax*h
        out.append(f'<rect x="{x0+i*bw+1.5:.2f}" y="{y0+h-bh:.2f}" width="{max(1,bw-3):.2f}" height="{bh:.2f}" rx="2" fill="url(#bar)"><title>Rp{edges[i]}–{edges[i+1]} jt: {counts[i]} laptop ({fmt(p,1)}%)</title></rect>')
    for i, edge in enumerate(edges):
        if i%2==0 or i==len(edges)-1:
            out.append(f'<text x="{x0+i*bw:.2f}" y="{y0+h+16}" font-size="13" text-anchor="middle">{edge}</text>')
    out.append(f'<path d="M{x0} {y0}V{y0+h}H{x0+w}" fill="none" stroke="#9BB0CB"/>')
    mx=x0+float(np.median(vals))/upper*w
    out.append(f'<path d="M{mx:.2f} {y0}V{y0+h}" stroke="#03195B" stroke-width="1.6" stroke-dasharray="4 3"/><text x="{mx+5:.2f}" y="{y0+10}" font-size="12" fill="#03195B">Median</text>')
    out.append('<text x="245" y="190" text-anchor="middle" font-size="13">Harga (Rp juta) • interval 10 juta</text>')
    return svg_image(''.join(out),'0 0 470 198','Histogram harga: '+', '.join(f'{a}–{b} juta: {c} laptop' for a,b,c in zip(edges[:-1],edges[1:],counts)))


def brand_chart(counts):
    n=len(counts); x0=83; w=277; rh=17; ymax=max(1,int(counts.max()))
    out=[]
    for i,(brand,value) in enumerate(counts.items()):
        y=6+i*rh; bar=w*value/ymax
        out.append(f'<text x="{x0-7}" y="{y+10}" text-anchor="end" font-size="14">{esc(brand_name(brand))}</text><rect x="{x0}" y="{y}" width="{bar:.2f}" height="11.5" rx="2.5" fill="{["#1951FC","#3781FC","#669BFC"][min(i,2)]}"/><text x="{x0+bar+6:.2f}" y="{y+10}" font-weight="700" font-size="13">{fmt(value)}</text>')
    out.append(f'<text x="{x0+w/2}" y="{n*rh+20}" font-size="13" text-anchor="middle">Jumlah laptop</text>')
    return svg_image(''.join(out),f'0 0 402 {n*rh+26}','Top brand: '+', '.join(f'{brand_name(b)} {v}' for b,v in counts.items()))


def brand_prices(medians):
    vals=medians.to_numpy(float)/1e6
    ymax=max(10,math.ceil(vals.max()/10)*10)
    x0,y0,w,h=42,12,363,143; bw=w/len(vals)
    out=[]
    for tick in np.linspace(0,ymax,5):
        y=y0+h-tick/ymax*h
        out.append(f'<path d="M{x0} {y:.2f}H{x0+w}" stroke="#E5EDF8"/><text x="{x0-5}" y="{y+4:.2f}" text-anchor="end" font-size="13">{fmt(tick,0 if tick.is_integer() else 1)}</text>')
    for i,(b,v) in enumerate(zip(medians.index,vals)):
        bh=v/ymax*h; x=x0+i*bw+bw*.22
        out.append(f'<rect x="{x:.2f}" y="{y0+h-bh:.2f}" width="{bw*.56:.2f}" height="{bh:.2f}" rx="4" fill="{["#6B9FFC","#1951FC","#3781FC","#5F94F8","#85B3FC"][i%5]}"/><text x="{x+bw*.28:.2f}" y="{y0+h-bh-5:.2f}" text-anchor="middle" font-size="13" font-weight="700">{fmt(v,1)}</text><text x="{x+bw*.28:.2f}" y="{y0+h+17}" font-size="13" text-anchor="middle">{esc(brand_name(b))}</text>')
    out.append('<text x="220" y="191" text-anchor="middle" font-size="13">Median harga (Rp juta)</text>')
    return svg_image(''.join(out),'0 0 420 198','Median harga: '+', '.join(f'{brand_name(b)} {price(v,2)}' for b,v in medians.items()))


def table(headers, rows, classes=''):
    head=''.join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body=''.join('<tr>'+''.join(f'<td title="{esc(v)}">{esc(v)}</td>' for v in row)+'</tr>' for row in rows)
    return f'<table class="ed-table {classes}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def heatmap(corr):
    # Diverging scale: negative = purple, zero = pale neutral, positive = blue.
    def color(v):
        if pd.isna(v): return '#E5E7EB'
        target=(11,44,177) if v>=0 else (112,65,196)
        return '#'+''.join(f'{round(245+(t-245)*abs(v)):02x}' for t in target)
    headers=''.join(f'<th scope="col">{esc(n)}</th>' for n in corr.columns)
    rows=[]
    for name,row in corr.iterrows():
        cells=''.join(f'<td style="background:{color(v)};color:{"#fff" if pd.notna(v) and abs(v)>.58 else "#03195B"}" title="{esc(name)} × {esc(col)}: {fmt(v,3)}">{fmt(v,2)}</td>' for col,v in row.items())
        rows.append(f'<tr><th scope="row">{esc(name)}</th>{cells}</tr>')
    return f'<div class="ed-heat-wrap"><table class="ed-heat"><thead><tr><th></th>{headers}</tr></thead><tbody>{"".join(rows)}</tbody></table><div class="ed-scale"><span>−1</span><i></i><span>0</span><i></i><span>+1</span></div></div>'


def detail(label,title,content):
    return f'<details class="ed-detail"><summary><span class="ed-open-label">{esc(label)} ↗</span><span class="ed-close-label">Tutup detail ×</span></summary><div class="ed-detail-panel"><h3>{esc(title)}</h3>{content}<p class="ed-detail-help">Gunakan tombol Tutup detail untuk kembali.</p></div></details>'


def note(text):
    return f'<div class="ed-note">{icon("info")}<span>{esc(text)}</span></div>'


def panel(title, chip, content, foot='', extra='', cls=''):
    return f'<article class="ed-panel {cls}"><div class="ed-panel-head"><h2>{esc(title)}</h2>{extra or (f"<span class=\"ed-chip\">{esc(chip)}</span>" if chip else "")}</div>{content}{foot}</article>'


def _eda_html(raw, df):
    valid=df.copy()
    valid['price']=pd.to_numeric(valid['price'],errors='coerce')
    valid=valid[valid['price'].gt(0)&valid['brand'].notna()].copy()
    if valid.empty:
        return '<p>Tidak ada laptop dengan harga positif dan brand tersedia.</p>'
    counts=valid.brand.value_counts().head(10)
    medians=valid[valid.brand.isin(counts.index)].groupby('brand').price.median().reindex(counts.index)
    med5=medians.head(5)
    corr=valid[list(FEATURES)].apply(pd.to_numeric,errors='coerce').corr(method='pearson').rename(index=FEATURES,columns=FEATURES)
    price_corr=corr.loc['Harga'].drop('Harga').dropna()
    strongest=price_corr.abs().idxmax() if not price_corr.empty else None
    r=price_corr[strongest] if strongest is not None else None
    insight=f'{strongest} memiliki korelasi absolut terbesar dengan harga di antara fitur yang diuji.' if strongest is not None else 'Korelasi harga belum dapat dihitung.'
    raw_missing=int(raw.isna().sum().sum()); missing=int(df.isna().sum().sum()); duplicates=int(raw.duplicated().sum())
    placeholders=int(raw.eq('Tidak Diketahui').sum().sum()); constants=get_constant_columns(df)
    quality=get_data_quality_summary(df).sort_values('jumlah_missing',ascending=False)
    quality_rows=[(col,row.tipe_data,fmt(row.jumlah_missing),fmt(row.persentase_missing,2)+'%',fmt(row.jumlah_nilai_unik)) for col,row in quality.iterrows()]
    quality_html=(f'<p>Missing awal: {fmt(raw_missing)} · Placeholder: {fmt(placeholders)} · Missing sesudah: {fmt(missing)} · Duplikasi awal: {fmt(duplicates)} · Duplikasi sesudah: {fmt(df.duplicated().sum())}.</p>'
                  f'<p>Kolom konstan ({len(constants)}): {esc(", ".join(constants) or "Tidak ada")}. Kolom tersebut hanya diidentifikasi, bukan dihapus. Raw data tidak ditimpa; missing tidak diimputasi.</p>'
                  f'<p>EDA memakai harga positif dan brand tersedia: {fmt(len(valid))} dari {fmt(len(df))} baris. Tidak ada batas minimum PassMark pada EDA.</p>'
                  +table(['Variabel','Tipe data','Missing','% Missing','Unik'],quality_rows,'ed-full-table'))
    quality_detail=detail('Detail kualitas data','Pemeriksaan preprocessing',quality_html)
    sample=valid.sample(n=min(5,len(valid)),random_state=42)
    def sample_rows(frame,short=False):
        return [(str(row.nama_laptop).split(' / ')[0] if short else row.nama_laptop,brand_name(row.brand),price(row.price),fmt(row.ram_gb)+' GB',fmt(row.penyimpanan_internal_gb)+' GB') for row in frame.itertuples()]
    sample_headers=['Nama laptop','Brand','Harga','RAM','Storage']
    sample_detail=detail('Detail sampel','5 sampel laptop · nama dan harga lengkap',table(sample_headers,[(row.nama_laptop,brand_name(row.brand),'Rp'+fmt(row.price),fmt(row.ram_gb)+' GB',fmt(row.penyimpanan_internal_gb)+' GB') for row in sample.itertuples()],'ed-full-table')+'<p>Random state = 42. Sampel bukan rekomendasi atau peringkat.</p>')
    med_detail=detail('Top 10','Median harga 10 brand dengan jumlah laptop terbanyak',table(['Brand','Jumlah','Median harga'],[(brand_name(b),fmt(counts[b]),'Rp'+fmt(v)) for b,v in medians.items()],'ed-full-table'))
    corr_detail=detail('Metode','Korelasi Pearson', '<p>Nilai r berada pada rentang −1 sampai +1. Tanda menunjukkan arah, nilai absolut menunjukkan besarnya asosiasi linear. Missing numerik ditangani secara pairwise oleh pandas. GPU MHz adalah turbo clock, bukan skor benchmark GPU.</p><p>CPU single dan CPU multi adalah skor PassMark. Storage dalam GB; berat dalam gram; layar dalam inci. Nilai ekstrem belum dikeluarkan. Korelasi bukan kausalitas.</p>')
    pct=float(valid.price.between(15e6,30e6,inclusive='left').mean()*100)
    kpis=''.join([kpi('laptop',fmt(len(raw)),'Laptop'),kpi('cube',fmt(raw.shape[1]),'Variabel'),kpi('tag',fmt(valid.brand.nunique()),'Brand'),kpi('db',price(valid.price.median(),2),'Median harga')])
    return f'''<main class="ed-page">
    <header class="ed-header"><div class="ed-title"><div class="ed-breadcrumb">Analysis &nbsp;/&nbsp; Preprocessing &amp; EDA</div><h1>Preprocessing &amp; <span>EDA</span></h1><p>Eksplorasi karakteristik pasar laptop berdasarkan data yang telah dipersiapkan.</p></div><div class="ed-kpis">{kpis}</div></header>
    <section class="ed-pipeline" aria-label="Alur preprocessing"><strong>Preprocessing</strong><div class="ed-step"><b>01</b><span>Data awal <small>{fmt(len(raw))} baris</small></span></div><div class="ed-step"><b>02</b><span>Pemeriksaan <small>{fmt(duplicates)} duplikasi</small></span></div><div class="ed-step"><b>03</b><span>Normalisasi <small>{fmt(placeholders)} placeholder</small></span></div><div class="ed-step"><b>04</b><span>Data EDA <small>{fmt(missing)} missing sel</small></span></div>{quality_detail}</section>
    <section class="ed-grid">
      {panel('Distribusi Harga Laptop','Histogram',f'<div class="ed-chart-wrap">{histogram(valid.price)}</div>',note(f'{fmt(pct,1)}% laptop berharga Rp15–<30 juta.'))}
      {panel('Top 10 Brand','Jumlah laptop',f'<div class="ed-chart-wrap">{brand_chart(counts)}</div>')}
      {panel('Perbandingan Harga per Brand','',f'<div class="ed-chart-wrap">{brand_prices(med5)}</div>',note('Median harga pada lima brand dengan jumlah laptop terbanyak.'),med_detail)}
      {panel('Korelasi Fitur Utama','',heatmap(corr),extra=corr_detail,cls='ed-heat-panel')}
      {panel('Sampel Laptop','',table(sample_headers,sample_rows(sample,True),'ed-sample'),foot='<div class="ed-sample-note">5 observasi acak · random state 42</div>',extra=sample_detail,cls='ed-sample-panel')}
      <article class="ed-feature"><span class="ed-feature-tag">{icon('bulb')} Key Insight</span><h2>{esc(insight)}</h2><div class="ed-r"><strong>{'r = '+fmt(r,2) if r is not None else '—'}</strong><span>Korelasi Pearson<br/>dengan harga</span></div><p>Korelasi bukan kausalitas. Eksplorasi segmentasi spesifikasi lebih lanjut di halaman Modeling.</p><a href="modeling" target="_self">Eksplorasi Modeling →</a></article>
    </section></main>'''


def render() -> None:
    raw, df = _raw(), _data()
    css=(ASSETS/'eda.css').read_text(encoding='utf-8')
    st.html(f'<style>{css}</style>'+_eda_html(raw,df))
