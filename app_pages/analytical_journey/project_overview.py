"""Page 01 — editorial market overview (data-backed, single-screen desktop)."""
from __future__ import annotations

import base64
import html
import math
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

from src.components.dashboard import _data, _raw, _number

ASSETS = Path(__file__).resolve().parents[2] / "assets"


def _fmt(value: float, decimals: int = 1) -> str:
    return f"{value:,.{decimals}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def _price(value: float) -> str:
    return f"Rp{_fmt(value / 1_000_000, 2)} jt"


def _svg_image(svg: str, css_class: str, alt: str = "") -> str:
    # Streamlit's HTML sanitizer can remove inline SVG. Images are rendered
    # through the same data-URI approach as the existing laptop illustration.
    svg = svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    payload = base64.b64encode(svg.encode('utf-8')).decode('ascii')
    return f'<img class="{css_class}" src="data:image/svg+xml;base64,{payload}" alt="{html.escape(alt, quote=True)}"/>'


def _icon(name: str) -> str:
    paths = {
        "laptop": '<rect x="4" y="4" width="16" height="12" rx="2"/><path d="m4 17-2 4h20l-2-4M9 21h6"/>',
        "cube": '<path d="m12 2 9 5v10l-9 5-9-5V7l9-5Zm0 10 9-5M12 12 3 7m9 5v10"/>',
        "tag": '<path d="M3 3h8l10 10-8 8L3 11V3Z"/><circle cx="7.5" cy="7.5" r="1"/>',
        "db": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 4 16 4 16 0V5M4 12c0 4 16 4 16 0"/>',
        "arrow": '<path d="M4 12h15m-6-6 6 6-6 6"/>',
        "book": '<path d="M12 5v16M3 4c4-1 7 0 9 2 2-2 5-3 9-2v15c-4-1-7 0-9 2-2-2-5-3-9-2Z"/>',
        "spark": '<path d="m12 2 2.8 7.2L22 12l-7.2 2.8L12 22l-2.8-7.2L2 12l7.2-2.8L12 2Z"/>',
        "bulb": '<path d="M9 18h6m-5 4h4M8 15a7 7 0 1 1 8 0l-1 3H9l-1-3Z"/>',
        "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6m0-10v.1"/>',
        "trophy": '<path d="M7 3h10v6a5 5 0 0 1-10 0V3ZM7 5H3v3a4 4 0 0 0 4 4m10-7h4v3a4 4 0 0 1-4 4m-5 2v6m-5 1h10"/>',
    }
    color = "#FFE096" if name in {"bulb", "trophy"} else "#1951FC"
    svg = f'<svg viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'
    return _svg_image(svg, 'ov-icon')


def _kpi(icon: str, value: str, label: str) -> str:
    return (f'<div class="ov-kpi"><span class="ov-kpi-icon">{_icon(icon)}</span>'
            f'<div><div class="ov-kpi-value">{html.escape(value)}</div>'
            f'<div class="ov-kpi-label">{html.escape(label)}</div></div></div>')


def _histogram(prices: pd.Series) -> str:
    # Equal-width bins, with actual percentages and an explicit final bin edge.
    values = prices.to_numpy(dtype=float) / 1_000_000
    upper = max(10, int(math.ceil(values.max() / 10) * 10))
    edges = np.arange(0, upper + 10, 10)
    counts, _ = np.histogram(values, bins=edges)
    pct = counts / len(values) * 100
    ymax = max(5, math.ceil(float(pct.max()) / 5) * 5)
    x0, y0, w, h = 39, 12, 405, 148
    bw = w / len(counts)
    out = ['<svg class="ov-chart" viewBox="0 0 460 204" role="img" aria-label="Histogram persentase harga laptop, interval Rp10 juta">',
           '<defs><linearGradient id="ov-hist-bar" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#3781FC"/><stop offset="1" stop-color="#A9C9FF"/></linearGradient></defs>']
    for tick in np.linspace(0, ymax, 5):
        y = y0 + h - tick / ymax * h
        out.append(f'<path d="M{x0} {y:.2f}H{x0+w}" stroke="#E5EDF8"/><text x="{x0-7}" y="{y+4:.2f}" text-anchor="end">{tick:g}%</text>')
    for i, (count, percent) in enumerate(zip(counts, pct)):
        bar_h = percent / ymax * h
        x = x0 + i * bw + 2
        lo, hi = edges[i], edges[i+1]
        out.append(f'<rect x="{x:.2f}" y="{y0+h-bar_h:.2f}" width="{max(1,bw-4):.2f}" height="{bar_h:.2f}" rx="2" fill="url(#ov-hist-bar)"><title>Rp{lo}–{hi} juta: {int(count)} laptop ({_fmt(percent)}%)</title></rect>')
    step = 20 if upper >= 80 else 10
    for tick in range(0, upper + 1, step):
        x = x0 + tick / upper * w
        out.append(f'<text x="{x:.2f}" y="178" text-anchor="middle">{tick}</text>')
    median_x = x0 + float(np.median(values)) / upper * w
    out.append(f'<path d="M{median_x:.2f} {y0}V{y0+h}" stroke="#0B2CB1" stroke-width="1.7" stroke-dasharray="4 3"><title>Median {_price(float(prices.median()))}</title></path>')
    out.append(f'<path d="M{x0} {y0}V{y0+h}H{x0+w}" fill="none" stroke="#9CB2D1"/><text x="{x0+w/2}" y="196" text-anchor="middle">Harga laptop (Rp juta)</text></svg>')
    return _svg_image(''.join(out).replace('<text ', '<text font-family="Arial,sans-serif" font-size="12" fill="#354A6B" '), 'ov-chart', 'Histogram distribusi harga laptop, interval Rp10 juta')


def _brand_chart(brands: pd.Series) -> str:
    top = brands.head(5)
    if top.empty:
        return '<p class="ov-empty">Data brand tidak tersedia.</p>'
    maximum = int(top.max())
    out = ['<svg class="ov-chart ov-brand-chart" viewBox="0 0 310 190" role="img" aria-label="Lima brand dengan jumlah laptop terbanyak">',
           '<defs><linearGradient id="ov-brand-bar"><stop stop-color="#78B9F9"/><stop offset="1" stop-color="#1951FC"/></linearGradient></defs>']
    for i, (brand, count) in enumerate(top.items()):
        name = html.escape({"Asus": "ASUS", "Msi": "MSI", "Hp": "HP", "Lg": "LG"}.get(str(brand), str(brand)))
        y = 10 + 33*i
        width = 176 * int(count) / maximum
        out.append(f'<text x="75" y="{y+14}" text-anchor="end">{name}</text><rect x="85" y="{y}" width="{width:.2f}" height="20" rx="5" fill="url(#ov-brand-bar)"><title>{name}: {int(count)} laptop</title></rect><text x="{90+width:.2f}" y="{y+14}" class="ov-bar-count">{int(count)}</text>')
    return _svg_image((''.join(out) + '</svg>').replace('<text ', '<text font-family="Arial,sans-serif" font-size="12" fill="#354A6B" '), 'ov-chart ov-brand-chart', 'Lima brand dengan jumlah laptop terbanyak')


def _overview_html(df: pd.DataFrame, raw_columns: int) -> str:
    prices = pd.to_numeric(df['price'], errors='coerce')
    prices = prices[prices.notna() & np.isfinite(prices) & (prices > 0)]
    brands = df['brand'].dropna().astype(str).value_counts()
    total = len(df)
    laptop_art = base64.b64encode((ASSETS / 'images' / 'overview-laptop.svg').read_bytes()).decode('ascii')
    median = _price(float(prices.median())) if len(prices) else '—'
    under = int((prices < 40_000_000).sum())
    share = _fmt(under / len(prices) * 100) if len(prices) else '—'
    in_range = int(((prices >= 15_000_000) & (prices < 30_000_000)).sum())
    range_share = _fmt(in_range / len(prices) * 100) if len(prices) else '—'
    top_brand = html.escape(str(brands.index[0])) if len(brands) else '—'
    top_count = int(brands.iloc[0]) if len(brands) else 0
    histogram = _histogram(prices) if len(prices) else '<p class="ov-empty">Data harga valid tidak tersedia.</p>'
    brand_chart = _brand_chart(brands)
    kpis = ''.join((_kpi('laptop', _number(total), 'Laptop dalam dataset'), _kpi('cube', _number(raw_columns), 'Variabel'), _kpi('tag', _number(len(brands)), 'Brand'), _kpi('db', median, 'Median harga')))
    price_note = f'{range_share}% laptop berharga Rp15–&lt;30 juta.' if len(prices) else 'Belum tersedia data harga valid.'
    brand_note = f'<strong>{top_brand}</strong> memiliki {top_count} laptop, terbanyak dalam dataset.' if len(brands) else 'Belum tersedia data brand.'
    insight = f'<strong>{share}%</strong><span>laptop dalam dataset memiliki harga di bawah Rp40 juta.</span>' if len(prices) else '<span>Data harga valid belum tersedia.</span>'
    return f'''<main class="ov-page" aria-label="Overview LAPTOPSCOPE">
      <section class="ov-hero">
        <div class="ov-hero-copy">
          <div class="ov-eyebrow">{_icon('spark')} Laptop Analytics Dashboard</div>
          <h1>Discover More.<br>Choose <span>Smarter.</span></h1>
          <p>Platform untuk membantu pencarian laptop melalui fitur Laptop Finder yang memungkinkan pengguna menyaring perangkat berdasarkan spesifikasi dan kebutuhan tertentu.
</p>
          <div class="ov-actions">
            <a class="ov-primary" href="./preprocessing-eda" target="_self">Mulai Eksplorasi {_icon('arrow')}</a>
            <details class="ov-about"><summary>{_icon('book')} Tentang Proyek</summary><div class="ov-about-panel"><h3>Latar Belakang LAPTOPSCOPE</h3><p>Meningkatnya kebutuhan laptop untuk menunjang aktivitas perkuliahan hingga pekerjaan membuat pengguna perlu mempertimbangkan spesifikasi dan harga sebelum membeli. Dengan beragam pilihan dan kombinasi keduanya, menemukan perangkat yang sesuai kebutuhan sekaligus menawarkan nilai terbaik menjadi tantangan tersendiri. LAPTOPSCOPE hadir sebagai platform eksplorasi pasar laptop melalui analisis harga, spesifikasi, performa, dan karakteristik produk untuk membantu pengguna memahami pilihan yang tersedia.
</p></div></details>
          </div>
        </div>
        <div class="ov-hero-visual">
          <div class="ov-ambient"></div>
          <img src="data:image/svg+xml;base64,{laptop_art}" alt="Ilustrasi laptop dengan dashboard analitik" class="ov-laptop-art"/>
          <div class="ov-float ov-float-left"><span>{_icon('laptop')}</span><div><strong>{_number(total)}</strong><small>Total laptop</small></div></div>
          <div class="ov-float ov-float-right"><span>{_icon('tag')}</span><div><strong>{_number(len(brands))}</strong><small>Brand</small></div></div>
          <span class="ov-art-caption">Ilustrasi dashboard</span>
        </div>
      </section>
      <section class="ov-kpis" aria-label="Ringkasan dataset">{kpis}</section>
      <section class="ov-grid" aria-label="Gambaran pasar laptop">
        <article class="ov-feature">
          <div class="ov-feature-top">{_icon('bulb')} Key Insight</div>
          <h2>Harga bukan satu-satunya pertimbangan dalam memilih laptop.</h2>
          <div class="ov-feature-stat">{insight}</div>
          <a href="./laptop-finder" target="_self" class="ov-feature-link">{_icon('arrow')} Temukan laptop sesuai anggaran</a>
          <span class="ov-orbit ov-orbit-one"></span><span class="ov-orbit ov-orbit-two"></span>
        </article>
        <article class="ov-panel">
          <div class="ov-panel-head"><div><div class="ov-panel-kicker">Gambaran Pasar Laptop</div><h2>Distribusi Harga Laptop</h2></div><span class="ov-chip">Median: {median}</span></div>
          <div class="ov-chart-wrap">{histogram}</div>
          <div class="ov-note">{_icon('info')}<span>{price_note}</span></div>
        </article>
        <article class="ov-panel">
          <div class="ov-panel-head"><div><div class="ov-panel-kicker">Peta Brand</div><h2>Brand dengan Laptop Terbanyak</h2></div></div>
          <div class="ov-chart-wrap">{brand_chart}</div>
          <div class="ov-note">{_icon('trophy')}<span>{brand_note}</span></div>
        </article>
      </section>
    </main>'''


def render() -> None:
    df = _data()
    raw = _raw()
    css = (ASSETS / 'overview.css').read_text(encoding='utf-8')
    st.html(f'<style>{css}</style>' + _overview_html(df, raw.shape[1]))
